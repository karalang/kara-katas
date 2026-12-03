"""A small RV32IM assembler for the rv32 app's guest programs.

Code is placed at CODE_BASE, data at DATA_BASE. Prints each guest as a
word table (code) and a byte string (data)."""
import json, sys

CODE_BASE = 0x1000
DATA_BASE = 0x8000

REGS = {f"x{i}": i for i in range(32)}
ABI = "zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6".split()
REGS.update({n: i for i, n in enumerate(ABI)})
REGS["fp"] = 8

R = {  # name: (funct7, funct3)
    "add": (0, 0), "sub": (0x20, 0), "sll": (0, 1), "slt": (0, 2), "sltu": (0, 3),
    "xor": (0, 4), "srl": (0, 5), "sra": (0x20, 5), "or": (0, 6), "and": (0, 7),
    "mul": (1, 0), "mulh": (1, 1), "mulhsu": (1, 2), "mulhu": (1, 3),
    "div": (1, 4), "divu": (1, 5), "rem": (1, 6), "remu": (1, 7),
}
IMM = {"addi": 0, "slti": 2, "sltiu": 3, "xori": 4, "ori": 6, "andi": 7}
SHI = {"slli": (0, 1), "srli": (0, 5), "srai": (0x20, 5)}
LOAD = {"lb": 0, "lh": 1, "lw": 2, "lbu": 4, "lhu": 5}
STORE = {"sb": 0, "sh": 1, "sw": 2}
BR = {"beq": 0, "bne": 1, "blt": 4, "bge": 5, "bltu": 6, "bgeu": 7}


def reg(s):
    return REGS[s.strip()]


def mem_operand(s):  # "8(sp)"
    off, r = s.strip().rstrip(")").split("(")
    return int(off or "0", 0), reg(r)


def enc_r(f7, rs2, rs1, f3, rd, op):
    return (f7 << 25) | (rs2 << 20) | (rs1 << 15) | (f3 << 12) | (rd << 7) | op


def enc_i(imm, rs1, f3, rd, op):
    assert -2048 <= imm < 2048, imm
    return ((imm & 0xFFF) << 20) | (rs1 << 15) | (f3 << 12) | (rd << 7) | op


def enc_s(imm, rs2, rs1, f3, op):
    assert -2048 <= imm < 2048, imm
    imm &= 0xFFF
    return ((imm >> 5) << 25) | (rs2 << 20) | (rs1 << 15) | (f3 << 12) | ((imm & 31) << 7) | op


def enc_b(imm, rs2, rs1, f3):
    assert -4096 <= imm < 4096 and imm % 2 == 0, imm
    imm &= 0x1FFF
    return (((imm >> 12) & 1) << 31) | (((imm >> 5) & 0x3F) << 25) | (rs2 << 20) | (rs1 << 15) \
        | (f3 << 12) | (((imm >> 1) & 0xF) << 8) | (((imm >> 11) & 1) << 7) | 0x63


def enc_j(imm, rd):
    assert -(1 << 20) <= imm < (1 << 20) and imm % 2 == 0, imm
    imm &= 0x1FFFFF
    return (((imm >> 20) & 1) << 31) | (((imm >> 1) & 0x3FF) << 21) | (((imm >> 11) & 1) << 20) \
        | (((imm >> 12) & 0xFF) << 12) | (rd << 7) | 0x6F


def hi_lo(v):
    v &= 0xFFFFFFFF
    lo = v & 0xFFF
    if lo >= 0x800:
        lo -= 0x1000
    hi = ((v - lo) >> 12) & 0xFFFFF
    return hi, lo


def size_of(op, args):
    if op == "li":
        v = int(args[1], 0)
        return 1 if -2048 <= v < 2048 else 2
    if op == "la":
        return 2
    return 1


def assemble(text, data_text=""):
    # data
    data = bytearray()
    labels = {}
    for line in data_text.splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        if line.endswith(":"):
            labels[line[:-1]] = DATA_BASE + len(data)
            continue
        d, _, rest = line.partition(" ")
        if d == ".string":
            data += json.loads(rest).encode()
        elif d == ".space":
            data += bytes(int(rest, 0))
        elif d == ".word":
            for w in rest.split(","):
                data += (int(w, 0) & 0xFFFFFFFF).to_bytes(4, "little")
        elif d == ".align":
            while len(data) % int(rest):
                data.append(0)
        else:
            raise SystemExit(f"bad directive {line}")
    # pass 1
    items = []
    pc = CODE_BASE
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        while ":" in line.split()[0] if line else False:
            lab, _, line = line.partition(":")
            labels[lab.strip()] = pc
            line = line.strip()
            if not line:
                break
        if not line:
            continue
        op, _, rest = line.partition(" ")
        args = [a.strip() for a in rest.split(",")] if rest.strip() else []
        items.append((pc, op, args))
        pc += 4 * size_of(op, args)
    # pass 2
    words = []

    def val(s, pc):
        s = s.strip()
        if s in labels:
            return labels[s]
        return int(s, 0)

    for pc, op, a in items:
        out = []
        if op in R:
            f7, f3 = R[op]
            out.append(enc_r(f7, reg(a[2]), reg(a[1]), f3, reg(a[0]), 0x33))
        elif op in IMM:
            out.append(enc_i(int(a[2], 0), reg(a[1]), IMM[op], reg(a[0]), 0x13))
        elif op in SHI:
            f7, f3 = SHI[op]
            out.append(enc_r(f7, int(a[2], 0), reg(a[1]), f3, reg(a[0]), 0x13))
        elif op in LOAD:
            off, rs1 = mem_operand(a[1])
            out.append(enc_i(off, rs1, LOAD[op], reg(a[0]), 0x03))
        elif op in STORE:
            off, rs1 = mem_operand(a[1])
            out.append(enc_s(off, reg(a[0]), rs1, STORE[op], 0x23))
        elif op in BR:
            out.append(enc_b(val(a[2], pc) - pc, reg(a[1]), reg(a[0]), BR[op]))
        elif op in ("beqz", "bnez"):
            out.append(enc_b(val(a[1], pc) - pc, 0, reg(a[0]), 0 if op == "beqz" else 1))
        elif op == "lui":
            out.append((int(a[1], 0) << 12) | (reg(a[0]) << 7) | 0x37)
        elif op == "auipc":
            out.append((int(a[1], 0) << 12) | (reg(a[0]) << 7) | 0x17)
        elif op == "jal":
            if len(a) == 1:
                a = ["ra"] + a
            out.append(enc_j(val(a[1], pc) - pc, reg(a[0])))
        elif op == "jalr":
            off, rs1 = mem_operand(a[1])
            out.append(enc_i(off, rs1, 0, reg(a[0]), 0x67))
        elif op == "j":
            out.append(enc_j(val(a[0], pc) - pc, 0))
        elif op == "call":
            out.append(enc_j(val(a[0], pc) - pc, 1))
        elif op == "ret":
            out.append(enc_i(0, 1, 0, 0, 0x67))
        elif op == "mv":
            out.append(enc_i(0, reg(a[1]), 0, reg(a[0]), 0x13))
        elif op == "not":
            out.append(enc_i(-1, reg(a[1]), 4, reg(a[0]), 0x13))
        elif op == "nop":
            out.append(enc_i(0, 0, 0, 0, 0x13))
        elif op == "li":
            v = int(a[1], 0)
            if -2048 <= v < 2048:
                out.append(enc_i(v, 0, 0, reg(a[0]), 0x13))
            else:
                hi, lo = hi_lo(v)
                out.append((hi << 12) | (reg(a[0]) << 7) | 0x37)
                out.append(enc_i(lo, reg(a[0]), 0, reg(a[0]), 0x13))
        elif op == "la":
            target = val(a[1], pc)
            hi, lo = hi_lo(target - pc)
            out.append((hi << 12) | (reg(a[0]) << 7) | 0x17)
            out.append(enc_i(lo, reg(a[0]), 0, reg(a[0]), 0x13))
        elif op == "ecall":
            out.append(0x73)
        elif op == ".word":
            out.append(int(a[0], 0) & 0xFFFFFFFF)
        else:
            raise SystemExit(f"unknown op {op} {a}")
        assert len(out) == size_of(op, a), (op, a)
        words += out
    return words, bytes(data), labels

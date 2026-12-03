"""Mirror of rv32 and rv32_demo: the same RV32IM emulator and the same
program, in plain Python. It wrote expected.out. Run with
`python3 -I -B rv32_demo.py`; `rv32_demo.py bench` runs the long guest
(slowly: 120 million instructions)."""

import sys

MASK = 0xFFFFFFFF
MEMORY_SIZE = 0x10000
CODE_BASE = 0x1000
DATA_BASE = 0x8000
SYS_WRITE = 64
SYS_EXIT = 93
LIMIT = 1_000_000

NAMES = ("zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 "
         "s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6").split()


class Trap(Exception):
    def __init__(self, text):
        self.text = text


def signed(v):
    return v - (1 << 32) if v & 0x80000000 else v


def sext(v, bits):
    v &= (1 << bits) - 1
    return v - (1 << bits) if v >> (bits - 1) else v


class Memory:
    def __init__(self, size):
        self.bytes = bytearray(size)

    def range(self, addr, length):
        end = addr + length
        if end > len(self.bytes):
            first_out = addr if addr >= len(self.bytes) else len(self.bytes)
            raise Trap("access fault at 0x%08x" % first_out)
        return addr, end

    def load(self, addr, width):
        if addr % width:
            raise Trap("misaligned %d-byte access at 0x%08x" % (width, addr))
        a, b = self.range(addr, width)
        return int.from_bytes(self.bytes[a:b], "little")

    def store(self, addr, width, value):
        if addr % width:
            raise Trap("misaligned %d-byte access at 0x%08x" % (width, addr))
        a, b = self.range(addr, width)
        self.bytes[a:b] = (value & ((1 << (8 * width)) - 1)).to_bytes(width, "little")

    def write_bytes(self, addr, data):
        a, b = self.range(addr, len(data))
        self.bytes[a:b] = data

    def read_bytes(self, addr, length):
        a, b = self.range(addr, length)
        return bytes(self.bytes[a:b])


def decode(w):
    """(op, rd, rs1, rs2, imm), or None."""
    opcode = w & 0x7F
    rd = (w >> 7) & 31
    f3 = (w >> 12) & 7
    rs1 = (w >> 15) & 31
    rs2 = (w >> 20) & 31
    f7 = w >> 25
    imm_i = sext(w >> 20, 12)
    if opcode == 0x37:
        return ("lui", rd, rs1, rs2, signed(w & 0xFFFFF000))
    if opcode == 0x17:
        return ("auipc", rd, rs1, rs2, signed(w & 0xFFFFF000))
    if opcode == 0x6F:
        imm = ((w >> 31) << 20) | (w & 0xFF000) | (((w >> 20) & 1) << 11) | (((w >> 21) & 0x3FF) << 1)
        return ("jal", rd, rs1, rs2, sext(imm, 21))
    if opcode == 0x67 and f3 == 0:
        return ("jalr", rd, rs1, rs2, imm_i)
    if opcode == 0x63:
        op = {0: "beq", 1: "bne", 4: "blt", 5: "bge", 6: "bltu", 7: "bgeu"}.get(f3)
        imm = ((w >> 31) << 12) | (((w >> 7) & 1) << 11) | (((w >> 25) & 0x3F) << 5) | (((w >> 8) & 0xF) << 1)
        return (op, rd, rs1, rs2, sext(imm, 13)) if op else None
    if opcode == 0x03:
        op = {0: "lb", 1: "lh", 2: "lw", 4: "lbu", 5: "lhu"}.get(f3)
        return (op, rd, rs1, rs2, imm_i) if op else None
    if opcode == 0x23:
        op = {0: "sb", 1: "sh", 2: "sw"}.get(f3)
        imm = sext(((w >> 25) << 5) | ((w >> 7) & 31), 12)
        return (op, rd, rs1, rs2, imm) if op else None
    if opcode == 0x13:
        op = {0: "addi", 2: "slti", 3: "sltiu", 4: "xori", 6: "ori", 7: "andi"}.get(f3)
        if op:
            return (op, rd, rs1, rs2, imm_i)
        op = {(1, 0): "slli", (5, 0): "srli", (5, 0x20): "srai"}.get((f3, f7))
        return (op, rd, rs1, rs2, rs2) if op else None
    if opcode == 0x33:
        op = {(0, 0): "add", (0x20, 0): "sub", (0, 1): "sll", (0, 2): "slt", (0, 3): "sltu",
              (0, 4): "xor", (0, 5): "srl", (0x20, 5): "sra", (0, 6): "or", (0, 7): "and",
              (1, 0): "mul", (1, 1): "mulh", (1, 2): "mulhsu", (1, 3): "mulhu",
              (1, 4): "div", (1, 5): "divu", (1, 6): "rem", (1, 7): "remu"}.get((f7, f3))
        return (op, rd, rs1, rs2, 0) if op else None
    if opcode == 0x73:
        if w == 0x73:
            return ("ecall", rd, rs1, rs2, 0)
        if w == 0x00100073:
            return ("ebreak", rd, rs1, rs2, 0)
    return None


def text_of(inst):
    op, rd, rs1, rs2, imm = inst
    rd, rs1, rs2 = NAMES[rd], NAMES[rs1], NAMES[rs2]
    if op in ("lui", "auipc"):
        return "%s %s, 0x%x" % (op, rd, (imm & MASK) >> 12)
    if op == "jal":
        return "%s %s, %d" % (op, rd, imm)
    if op in ("jalr", "lb", "lh", "lw", "lbu", "lhu"):
        return "%s %s, %d(%s)" % (op, rd, imm, rs1)
    if op in ("sb", "sh", "sw"):
        return "%s %s, %d(%s)" % (op, rs2, imm, rs1)
    if op in ("beq", "bne", "blt", "bge", "bltu", "bgeu"):
        return "%s %s, %s, %d" % (op, rs1, rs2, imm)
    if op in ("addi", "slti", "sltiu", "xori", "ori", "andi", "slli", "srli", "srai"):
        return "%s %s, %s, %d" % (op, rd, rs1, imm)
    if op in ("ecall", "ebreak"):
        return op
    return "%s %s, %s, %s" % (op, rd, rs1, rs2)


def alu(op, a, b):
    sa, sb = signed(a), signed(b)
    if op in ("add", "addi"):
        return (a + b) & MASK
    if op == "sub":
        return (a - b) & MASK
    if op in ("sll", "slli"):
        return (a << (b & 31)) & MASK
    if op in ("srl", "srli"):
        return a >> (b & 31)
    if op in ("sra", "srai"):
        return (sa >> (b & 31)) & MASK
    if op in ("slt", "slti"):
        return int(sa < sb)
    if op in ("sltu", "sltiu"):
        return int(a < b)
    if op in ("xor", "xori"):
        return a ^ b
    if op in ("or", "ori"):
        return a | b
    if op in ("and", "andi"):
        return a & b
    if op == "mul":
        return (a * b) & MASK
    if op == "mulh":
        return ((sa * sb) >> 32) & MASK
    if op == "mulhsu":
        return ((sa * b) >> 32) & MASK
    if op == "mulhu":
        return (a * b) >> 32
    if op == "div":
        if b == 0:
            return MASK
        if sa == -(1 << 31) and sb == -1:
            return a
        q = abs(sa) // abs(sb)
        return (q if (sa < 0) == (sb < 0) else -q) & MASK
    if op == "divu":
        return MASK if b == 0 else a // b
    if op == "rem":
        if b == 0:
            return a
        if sa == -(1 << 31) and sb == -1:
            return 0
        r = abs(sa) % abs(sb)
        return (-r if sa < 0 else r) & MASK
    if op == "remu":
        return a if b == 0 else a % b
    raise AssertionError(op)


IMMEDIATE = {"addi", "slti", "sltiu", "xori", "ori", "andi", "slli", "srli", "srai"}


class Cpu:
    def __init__(self, mem, entry, stack_top):
        self.regs = [0] * 32
        self.pc = entry
        self.retired = 0
        self.mem = mem
        self.stdout = bytearray()
        self.set_reg(2, stack_top)

    def set_reg(self, r, v):
        if r:
            self.regs[r] = v & MASK

    def run(self, limit):
        while self.retired < limit:
            pc = self.pc
            try:
                code = self.step()
            except Trap as t:
                return ("trap", pc, t.text)
            if code is not None:
                return ("code", code)
        return ("limit",)

    def step(self):
        word = self.mem.load(self.pc, 4)
        inst = decode(word)
        if inst is None:
            raise Trap("illegal instruction 0x%08x" % word)
        code = self.execute(inst)
        self.retired += 1
        return code

    def execute(self, inst):
        op, rd, rs1, rs2, imm = inst
        a, b = self.regs[rs1], self.regs[rs2]
        uimm = imm & MASK
        nxt = (self.pc + 4) & MASK
        if op == "lui":
            self.set_reg(rd, uimm)
        elif op == "auipc":
            self.set_reg(rd, self.pc + uimm)
        elif op == "jal":
            self.set_reg(rd, nxt)
            nxt = (self.pc + uimm) & MASK
        elif op == "jalr":
            target = (a + uimm) & MASK & ~1
            self.set_reg(rd, nxt)
            nxt = target
        elif op in ("beq", "bne", "blt", "bge", "bltu", "bgeu"):
            taken = {"beq": a == b, "bne": a != b, "blt": signed(a) < signed(b),
                     "bge": signed(a) >= signed(b), "bltu": a < b, "bgeu": a >= b}[op]
            if taken:
                nxt = (self.pc + uimm) & MASK
        elif op in ("lb", "lh", "lw", "lbu", "lhu"):
            addr = (a + uimm) & MASK
            if op == "lb":
                v = sext(self.mem.load(addr, 1), 8) & MASK
            elif op == "lh":
                v = sext(self.mem.load(addr, 2), 16) & MASK
            elif op == "lw":
                v = self.mem.load(addr, 4)
            elif op == "lbu":
                v = self.mem.load(addr, 1)
            else:
                v = self.mem.load(addr, 2)
            self.set_reg(rd, v)
        elif op in ("sb", "sh", "sw"):
            self.mem.store((a + uimm) & MASK, {"sb": 1, "sh": 2, "sw": 4}[op], b)
        elif op == "ecall":
            return self.ecall()
        elif op == "ebreak":
            raise Trap("breakpoint")
        else:
            self.set_reg(rd, alu(op, a, uimm if op in IMMEDIATE else b))
        if nxt % 4:
            raise Trap("misaligned 4-byte access at 0x%08x" % nxt)
        self.pc = nxt
        return None

    def ecall(self):
        number = self.regs[17]
        if number == SYS_WRITE:
            buf, length = self.regs[11], self.regs[12]
            self.stdout += self.mem.read_bytes(buf, length)
            self.set_reg(10, length)
        elif number == SYS_EXIT:
            return signed(self.regs[10])
        else:
            raise Trap("unknown ecall %d" % number)
        self.pc = (self.pc + 4) & MASK
        return None


def load(code, data):
    mem = Memory(MEMORY_SIZE)
    for i, w in enumerate(code):
        mem.store(CODE_BASE + 4 * i, 4, w)
    mem.write_bytes(DATA_BASE, data)
    return Cpu(mem, CODE_BASE, MEMORY_SIZE)


def describe(exit, retired):
    if exit[0] == "code":
        return "exit %d after %d instructions" % (exit[1], retired)
    if exit[0] == "trap":
        return "trap at pc 0x%08x: %s after %d instructions" % (exit[1], exit[2], retired)
    return "stopped at the limit after %d instructions" % retired


def run(name, code, data, limit):
    print("== %s ==" % name)
    try:
        cpu = load(code, data)
    except Trap as t:
        print("cannot load: %s" % t.text)
        return
    exit = cpu.run(limit)
    sys.stdout.write(cpu.stdout.decode("utf-8", "replace"))
    print(describe(exit, cpu.retired))


def disassemble(name, code, count):
    print("== %s disassembled ==" % name)
    for i, w in enumerate(code[:count]):
        inst = decode(w)
        addr = CODE_BASE + 4 * i
        print("  %08x  %08x  %s" % (addr, w, text_of(inst) if inst else "(illegal)"))


def main():
    if sys.argv[1:2] == ["bench"]:
        run("mix", MIX_CODE, MIX_DATA, 1 << 64)
        return
    run("hello", HELLO_CODE, HELLO_DATA, LIMIT)
    run("sieve", SIEVE_CODE, SIEVE_DATA, LIMIT)
    run("crc32", CRC32_CODE, CRC32_DATA, LIMIT)
    run("fib", FIB_CODE, FIB_DATA, LIMIT)
    run("arith", ARITH_CODE, ARITH_DATA, LIMIT)
    run("fault", FAULT_CODE, FAULT_DATA, LIMIT)
    run("exit3", EXIT3_CODE, EXIT3_DATA, LIMIT)
    run("mix, cut short", MIX_CODE, MIX_DATA, 5000)
    broken = list(HELLO_CODE)
    broken[2] = 0xFFFFFFFF
    run("hello, one word broken", broken, HELLO_DATA, LIMIT)
    disassemble("fib", FIB_CODE, 24)


# The guest programs: code words and initial data.

HELLO_CODE = [
    0x00007517, 0x00050513, 0x01000593, 0x00c000ef, 0x00000513, 0x11c0006f,
    0x00058613, 0x00050593, 0x00100513, 0x04000893, 0x00000073, 0x00008067,
    0xff010113, 0x01010293, 0x00a00313, 0x026573b3, 0x02655533, 0x03038393,
    0xfff28293, 0x00728023, 0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593,
    0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xfa055ee3,
    0xff010113, 0x00112623, 0x00a12423, 0x02d00293, 0x00510023, 0x00010593,
    0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x00812503, 0x40a00533,
    0xf89ff0ef, 0x00c12083, 0x01010113, 0x00008067, 0xff010113, 0x00800293,
    0x00010313, 0x01c55393, 0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393,
    0x03038393, 0x00730023, 0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593,
    0x00800613, 0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067,
    0xff010113, 0x00a00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
HELLO_DATA = bytes([
    104, 101, 108, 108, 111, 32, 102, 114, 111, 109, 32, 114,
    118, 51, 50, 10,
])

SIEVE_CODE = [
    0x00007417, 0x01940413, 0x3e800493, 0x00000913, 0x00000993, 0x00200293,
    0x0292de63, 0x00540333, 0x00034383, 0x02039463, 0x00190913, 0x005989b3,
    0x02528e33, 0x009e5c63, 0x01c40eb3, 0x00100f13, 0x01ee8023, 0x005e0e33,
    0xfedff06f, 0x00128293, 0xfc9ff06f, 0x00007517, 0xfac50513, 0x01300593,
    0x030000ef, 0x00090513, 0x040000ef, 0x00007517, 0xfa750513, 0x00600593,
    0x018000ef, 0x00098513, 0x028000ef, 0x0fc000ef, 0x00000513, 0x11c0006f,
    0x00058613, 0x00050593, 0x00100513, 0x04000893, 0x00000073, 0x00008067,
    0xff010113, 0x01010293, 0x00a00313, 0x026573b3, 0x02655533, 0x03038393,
    0xfff28293, 0x00728023, 0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593,
    0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xfa055ee3,
    0xff010113, 0x00112623, 0x00a12423, 0x02d00293, 0x00510023, 0x00010593,
    0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x00812503, 0x40a00533,
    0xf89ff0ef, 0x00c12083, 0x01010113, 0x00008067, 0xff010113, 0x00800293,
    0x00010313, 0x01c55393, 0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393,
    0x03038393, 0x00730023, 0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593,
    0x00800613, 0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067,
    0xff010113, 0x00a00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
SIEVE_DATA = bytes([
    112, 114, 105, 109, 101, 115, 32, 98, 101, 108, 111, 119,
    32, 49, 48, 48, 48, 58, 32, 44, 32, 115, 117, 109,
    32,
])

CRC32_CODE = [
    0x00007417, 0x00740413, 0x02b00493, 0xfff00913, 0xedb88a37, 0x320a0a13,
    0x02048a63, 0x00044283, 0x00594933, 0x00800313, 0x00197393, 0x00195913,
    0x00038463, 0x01494933, 0xfff30313, 0xfe0316e3, 0x00140413, 0xfff48493,
    0xfd1ff06f, 0xfff94913, 0x00007517, 0xfb050513, 0x00700593, 0x018000ef,
    0x00090513, 0x0b0000ef, 0x0fc000ef, 0x00000513, 0x11c0006f, 0x00058613,
    0x00050593, 0x00100513, 0x04000893, 0x00000073, 0x00008067, 0xff010113,
    0x01010293, 0x00a00313, 0x026573b3, 0x02655533, 0x03038393, 0xfff28293,
    0x00728023, 0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xfa055ee3, 0xff010113,
    0x00112623, 0x00a12423, 0x02d00293, 0x00510023, 0x00010593, 0x00100613,
    0x00100513, 0x04000893, 0x00000073, 0x00812503, 0x40a00533, 0xf89ff0ef,
    0x00c12083, 0x01010113, 0x00008067, 0xff010113, 0x00800293, 0x00010313,
    0x01c55393, 0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393, 0x03038393,
    0x00730023, 0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593, 0x00800613,
    0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xff010113,
    0x00a00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513, 0x04000893,
    0x00000073, 0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
CRC32_DATA = bytes([
    99, 114, 99, 51, 50, 58, 32, 84, 104, 101, 32, 113,
    117, 105, 99, 107, 32, 98, 114, 111, 119, 110, 32, 102,
    111, 120, 32, 106, 117, 109, 112, 115, 32, 111, 118, 101,
    114, 32, 116, 104, 101, 32, 108, 97, 122, 121, 32, 100,
    111, 103,
])

FIB_CODE = [
    0x01400513, 0x02c000ef, 0x00050413, 0x00007517, 0xff450513, 0x00a00593,
    0x058000ef, 0x00040513, 0x068000ef, 0x13c000ef, 0x00000513, 0x15c0006f,
    0x00200293, 0x02554c63, 0xff010113, 0x00112623, 0x00a12423, 0xfff50513,
    0xfe9ff0ef, 0x00a12223, 0x00812503, 0xffe50513, 0xfd9ff0ef, 0x00412283,
    0x00550533, 0x00c12083, 0x01010113, 0x00008067, 0x00058613, 0x00050593,
    0x00100513, 0x04000893, 0x00000073, 0x00008067, 0xff010113, 0x01010293,
    0x00a00313, 0x026573b3, 0x02655533, 0x03038393, 0xfff28293, 0x00728023,
    0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593, 0x00100513, 0x04000893,
    0x00000073, 0x01010113, 0x00008067, 0xfa055ee3, 0xff010113, 0x00112623,
    0x00a12423, 0x02d00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513,
    0x04000893, 0x00000073, 0x00812503, 0x40a00533, 0xf89ff0ef, 0x00c12083,
    0x01010113, 0x00008067, 0xff010113, 0x00800293, 0x00010313, 0x01c55393,
    0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393, 0x03038393, 0x00730023,
    0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593, 0x00800613, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xff010113, 0x00a00293,
    0x00510023, 0x00010593, 0x00100613, 0x00100513, 0x04000893, 0x00000073,
    0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
FIB_DATA = bytes([
    102, 105, 98, 40, 50, 48, 41, 32, 61, 32,
])

ARITH_CODE = [
    0x00007517, 0x00050513, 0x00b00593, 0x24c000ef, 0xff900293, 0x00200313,
    0x0262c533, 0x298000ef, 0x328000ef, 0x00007517, 0xfe750513, 0x00b00593,
    0x228000ef, 0xff900293, 0x00200313, 0x0262e533, 0x274000ef, 0x304000ef,
    0x00007517, 0xfce50513, 0x00a00593, 0x204000ef, 0x00700293, 0x00000313,
    0x0262c533, 0x250000ef, 0x2e0000ef, 0x00007517, 0xfb450513, 0x00a00593,
    0x1e0000ef, 0x00700293, 0x00000313, 0x0262e533, 0x22c000ef, 0x2bc000ef,
    0x00007517, 0xf9a50513, 0x00b00593, 0x1bc000ef, 0x00700293, 0x00000313,
    0x0262d533, 0x24c000ef, 0x298000ef, 0x00007517, 0xf8150513, 0x00d00593,
    0x198000ef, 0x800002b7, 0x00028293, 0xfff00313, 0x0262c533, 0x1e0000ef,
    0x270000ef, 0x00007517, 0xf6650513, 0x00d00593, 0x170000ef, 0x800002b7,
    0x00028293, 0xfff00313, 0x0262e533, 0x1b8000ef, 0x248000ef, 0x00007517,
    0xf4b50513, 0x00c00593, 0x148000ef, 0xffd00293, 0x00500313, 0x02629533,
    0x1d8000ef, 0x224000ef, 0x00007517, 0xf3350513, 0x01300593, 0x124000ef,
    0xfff00293, 0x00200313, 0x0262b533, 0x1b4000ef, 0x200000ef, 0x00007517,
    0xf2250513, 0x01500593, 0x100000ef, 0xfff00293, 0xfff00313, 0x0262a533,
    0x190000ef, 0x1dc000ef, 0x00007517, 0xf1350513, 0x01200593, 0x0dc000ef,
    0x000102b7, 0x00128293, 0x00010337, 0x00130313, 0x02628533, 0x164000ef,
    0x1b0000ef, 0x00007517, 0xef950513, 0x00e00593, 0x0b0000ef, 0xc0000293,
    0x00400313, 0x4062d533, 0x0fc000ef, 0x18c000ef, 0x00007517, 0xee350513,
    0x00e00593, 0x08c000ef, 0xc0000293, 0x00400313, 0x0062d533, 0x11c000ef,
    0x168000ef, 0x00007517, 0xecd50513, 0x00b00593, 0x068000ef, 0x00100293,
    0x02100313, 0x00629533, 0x0f8000ef, 0x144000ef, 0x00007517, 0xeb450513,
    0x00b00593, 0x044000ef, 0xfff00293, 0x00100313, 0x0062a533, 0x090000ef,
    0x120000ef, 0x00007517, 0xe9b50513, 0x00c00593, 0x020000ef, 0xfff00293,
    0x00100313, 0x0062b533, 0x06c000ef, 0x0fc000ef, 0x00000513, 0x11c0006f,
    0x00058613, 0x00050593, 0x00100513, 0x04000893, 0x00000073, 0x00008067,
    0xff010113, 0x01010293, 0x00a00313, 0x026573b3, 0x02655533, 0x03038393,
    0xfff28293, 0x00728023, 0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593,
    0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xfa055ee3,
    0xff010113, 0x00112623, 0x00a12423, 0x02d00293, 0x00510023, 0x00010593,
    0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x00812503, 0x40a00533,
    0xf89ff0ef, 0x00c12083, 0x01010113, 0x00008067, 0xff010113, 0x00800293,
    0x00010313, 0x01c55393, 0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393,
    0x03038393, 0x00730023, 0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593,
    0x00800613, 0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067,
    0xff010113, 0x00a00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
ARITH_DATA = bytes([
    100, 105, 118, 32, 45, 55, 32, 50, 32, 61, 32, 114,
    101, 109, 32, 45, 55, 32, 50, 32, 61, 32, 100, 105,
    118, 32, 55, 32, 48, 32, 61, 32, 114, 101, 109, 32,
    55, 32, 48, 32, 61, 32, 100, 105, 118, 117, 32, 55,
    32, 48, 32, 61, 32, 100, 105, 118, 32, 109, 105, 110,
    32, 45, 49, 32, 61, 32, 114, 101, 109, 32, 109, 105,
    110, 32, 45, 49, 32, 61, 32, 109, 117, 108, 104, 32,
    45, 51, 32, 53, 32, 61, 32, 109, 117, 108, 104, 117,
    32, 102, 102, 102, 102, 102, 102, 102, 102, 32, 50, 32,
    61, 32, 109, 117, 108, 104, 115, 117, 32, 45, 49, 32,
    102, 102, 102, 102, 102, 102, 102, 102, 32, 61, 32, 109,
    117, 108, 32, 54, 53, 53, 51, 55, 32, 54, 53, 53,
    51, 55, 32, 61, 32, 115, 114, 97, 32, 45, 49, 48,
    50, 52, 32, 52, 32, 61, 32, 115, 114, 108, 32, 45,
    49, 48, 50, 52, 32, 52, 32, 61, 32, 115, 108, 108,
    32, 49, 32, 51, 51, 32, 61, 32, 115, 108, 116, 32,
    45, 49, 32, 49, 32, 61, 32, 115, 108, 116, 117, 32,
    45, 49, 32, 49, 32, 61, 32,
])

FAULT_CODE = [
    0x00007517, 0x00050513, 0x01f00593, 0x018000ef, 0x000202b7, 0x00028293,
    0x0002a503, 0x00000513, 0x11c0006f, 0x00058613, 0x00050593, 0x00100513,
    0x04000893, 0x00000073, 0x00008067, 0xff010113, 0x01010293, 0x00a00313,
    0x026573b3, 0x02655533, 0x03038393, 0xfff28293, 0x00728023, 0xfe0516e3,
    0x01010e13, 0x405e0633, 0x00028593, 0x00100513, 0x04000893, 0x00000073,
    0x01010113, 0x00008067, 0xfa055ee3, 0xff010113, 0x00112623, 0x00a12423,
    0x02d00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513, 0x04000893,
    0x00000073, 0x00812503, 0x40a00533, 0xf89ff0ef, 0x00c12083, 0x01010113,
    0x00008067, 0xff010113, 0x00800293, 0x00010313, 0x01c55393, 0x00451513,
    0x00a00e13, 0x01c3c463, 0x02738393, 0x03038393, 0x00730023, 0x00130313,
    0xfff28293, 0xfc029ee3, 0x00010593, 0x00800613, 0x00100513, 0x04000893,
    0x00000073, 0x01010113, 0x00008067, 0xff010113, 0x00a00293, 0x00510023,
    0x00010593, 0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x01010113,
    0x00008067, 0x05d00893, 0x00000073,
]
FAULT_DATA = bytes([
    114, 101, 97, 100, 105, 110, 103, 32, 112, 97, 115, 116,
    32, 116, 104, 101, 32, 101, 110, 100, 32, 111, 102, 32,
    109, 101, 109, 111, 114, 121, 10,
])

EXIT3_CODE = [
    0x00007517, 0x00050513, 0x00f00593, 0x00c000ef, 0x00300513, 0x11c0006f,
    0x00058613, 0x00050593, 0x00100513, 0x04000893, 0x00000073, 0x00008067,
    0xff010113, 0x01010293, 0x00a00313, 0x026573b3, 0x02655533, 0x03038393,
    0xfff28293, 0x00728023, 0xfe0516e3, 0x01010e13, 0x405e0633, 0x00028593,
    0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067, 0xfa055ee3,
    0xff010113, 0x00112623, 0x00a12423, 0x02d00293, 0x00510023, 0x00010593,
    0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x00812503, 0x40a00533,
    0xf89ff0ef, 0x00c12083, 0x01010113, 0x00008067, 0xff010113, 0x00800293,
    0x00010313, 0x01c55393, 0x00451513, 0x00a00e13, 0x01c3c463, 0x02738393,
    0x03038393, 0x00730023, 0x00130313, 0xfff28293, 0xfc029ee3, 0x00010593,
    0x00800613, 0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067,
    0xff010113, 0x00a00293, 0x00510023, 0x00010593, 0x00100613, 0x00100513,
    0x04000893, 0x00000073, 0x01010113, 0x00008067, 0x05d00893, 0x00000073,
]
EXIT3_DATA = bytes([
    108, 101, 97, 118, 105, 110, 103, 32, 119, 105, 116, 104,
    32, 51, 10,
])

MIX_CODE = [
    0x2545f437, 0x49140413, 0x009894b7, 0x68048493, 0x00000913, 0x00d41293,
    0x00544433, 0x01145293, 0x00544433, 0x00541293, 0x00544433, 0x00890933,
    0x00791313, 0x01995393, 0x00736933, 0xfff48493, 0xfc049ae3, 0x00007517,
    0xfbc50513, 0x00500593, 0x018000ef, 0x00090513, 0x0b0000ef, 0x0fc000ef,
    0x00000513, 0x11c0006f, 0x00058613, 0x00050593, 0x00100513, 0x04000893,
    0x00000073, 0x00008067, 0xff010113, 0x01010293, 0x00a00313, 0x026573b3,
    0x02655533, 0x03038393, 0xfff28293, 0x00728023, 0xfe0516e3, 0x01010e13,
    0x405e0633, 0x00028593, 0x00100513, 0x04000893, 0x00000073, 0x01010113,
    0x00008067, 0xfa055ee3, 0xff010113, 0x00112623, 0x00a12423, 0x02d00293,
    0x00510023, 0x00010593, 0x00100613, 0x00100513, 0x04000893, 0x00000073,
    0x00812503, 0x40a00533, 0xf89ff0ef, 0x00c12083, 0x01010113, 0x00008067,
    0xff010113, 0x00800293, 0x00010313, 0x01c55393, 0x00451513, 0x00a00e13,
    0x01c3c463, 0x02738393, 0x03038393, 0x00730023, 0x00130313, 0xfff28293,
    0xfc029ee3, 0x00010593, 0x00800613, 0x00100513, 0x04000893, 0x00000073,
    0x01010113, 0x00008067, 0xff010113, 0x00a00293, 0x00510023, 0x00010593,
    0x00100613, 0x00100513, 0x04000893, 0x00000073, 0x01010113, 0x00008067,
    0x05d00893, 0x00000073,
]
MIX_DATA = bytes([
    109, 105, 120, 58, 32,
])

if __name__ == "__main__":
    main()

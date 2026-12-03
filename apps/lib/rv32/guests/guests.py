"""The rv32 app's guest programs in RV32IM assembly, and the tables
`orig/rv32_demo/src/guests.kara` holds: each guest's code words and its
initial data (trailing zero bytes dropped). `python3 -I -B guests.py` prints
that file."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asm import assemble  # noqa: E402

LIB = """
# print_str(a0 = address, a1 = length)
print_str:
    mv a2, a1
    mv a1, a0
    li a0, 1
    li a7, 64
    ecall
    ret
# print_u32(a0): decimal
print_u32:
    addi sp, sp, -16
    addi t0, sp, 16
    li t1, 10
pu_loop:
    remu t2, a0, t1
    divu a0, a0, t1
    addi t2, t2, 48
    addi t0, t0, -1
    sb t2, 0(t0)
    bnez a0, pu_loop
    addi t3, sp, 16
    sub a2, t3, t0
    mv a1, t0
    li a0, 1
    li a7, 64
    ecall
    addi sp, sp, 16
    ret
# print_i32(a0): signed decimal
print_i32:
    bge a0, zero, print_u32
    addi sp, sp, -16
    sw ra, 12(sp)
    sw a0, 8(sp)
    li t0, 45
    sb t0, 0(sp)
    mv a1, sp
    li a2, 1
    li a0, 1
    li a7, 64
    ecall
    lw a0, 8(sp)
    sub a0, zero, a0
    call print_u32
    lw ra, 12(sp)
    addi sp, sp, 16
    ret
# print_hex(a0): eight hex digits
print_hex:
    addi sp, sp, -16
    li t0, 8
    mv t1, sp
ph_loop:
    srli t2, a0, 28
    slli a0, a0, 4
    li t3, 10
    blt t2, t3, ph_digit
    addi t2, t2, 39
ph_digit:
    addi t2, t2, 48
    sb t2, 0(t1)
    addi t1, t1, 1
    addi t0, t0, -1
    bnez t0, ph_loop
    mv a1, sp
    li a2, 8
    li a0, 1
    li a7, 64
    ecall
    addi sp, sp, 16
    ret
# print_nl()
print_nl:
    addi sp, sp, -16
    li t0, 10
    sb t0, 0(sp)
    mv a1, sp
    li a2, 1
    li a0, 1
    li a7, 64
    ecall
    addi sp, sp, 16
    ret
exit:
    li a7, 93
    ecall
"""


def say(label, text):
    return f"    la a0, {label}\n    li a1, {len(text.encode())}\n    call print_str\n"


GUESTS = {}

GUESTS["hello"] = ("""
main:
    la a0, msg
    li a1, 16
    call print_str
    li a0, 0
    j exit
""", """
msg:
.string "hello from rv32\\n"
""")

GUESTS["sieve"] = ("""
main:
    la s0, flags
    li s1, 1000
    li s2, 0
    li s3, 0
    li t0, 2
outer:
    bge t0, s1, done
    add t1, s0, t0
    lbu t2, 0(t1)
    bnez t2, next
    addi s2, s2, 1
    add s3, s3, t0
    mul t3, t0, t0
inner:
    bge t3, s1, next
    add t4, s0, t3
    li t5, 1
    sb t5, 0(t4)
    add t3, t3, t0
    j inner
next:
    addi t0, t0, 1
    j outer
done:
""" + say("m1", "primes below 1000: ") + """
    mv a0, s2
    call print_u32
""" + say("m2", ", sum ") + """
    mv a0, s3
    call print_u32
    call print_nl
    li a0, 0
    j exit
""", """
m1:
.string "primes below 1000: "
m2:
.string ", sum "
flags:
.space 1000
""")

TEXT = "The quick brown fox jumps over the lazy dog"
GUESTS["crc32"] = ("""
main:
    la s0, text
    li s1, %d
    li s2, -1
    li s4, 0xEDB88320
byte:
    beqz s1, finish
    lbu t0, 0(s0)
    xor s2, s2, t0
    li t1, 8
bit:
    andi t2, s2, 1
    srli s2, s2, 1
    beqz t2, skip
    xor s2, s2, s4
skip:
    addi t1, t1, -1
    bnez t1, bit
    addi s0, s0, 1
    addi s1, s1, -1
    j byte
finish:
    not s2, s2
""" % len(TEXT) + say("m1", "crc32: ") + """
    mv a0, s2
    call print_hex
    call print_nl
    li a0, 0
    j exit
""", """
m1:
.string "crc32: "
text:
.string %s
""" % json.dumps(TEXT))

GUESTS["fib"] = ("""
main:
    li a0, 20
    call fib
    mv s0, a0
""" + say("m1", "fib(20) = ") + """
    mv a0, s0
    call print_u32
    call print_nl
    li a0, 0
    j exit
fib:
    li t0, 2
    blt a0, t0, fib_base
    addi sp, sp, -16
    sw ra, 12(sp)
    sw a0, 8(sp)
    addi a0, a0, -1
    call fib
    sw a0, 4(sp)
    lw a0, 8(sp)
    addi a0, a0, -2
    call fib
    lw t0, 4(sp)
    add a0, a0, t0
    lw ra, 12(sp)
    addi sp, sp, 16
fib_base:
    ret
""", """
m1:
.string "fib(20) = "
""")

# Edge semantics of the M extension and the shifts, each printed.
ARITH = [
    ("div -7 2", "div", -7, 2, "i"),
    ("rem -7 2", "rem", -7, 2, "i"),
    ("div 7 0", "div", 7, 0, "i"),
    ("rem 7 0", "rem", 7, 0, "i"),
    ("divu 7 0", "divu", 7, 0, "h"),
    ("div min -1", "div", -2147483648, -1, "i"),
    ("rem min -1", "rem", -2147483648, -1, "i"),
    ("mulh -3 5", "mulh", -3, 5, "h"),
    ("mulhu ffffffff 2", "mulhu", -1, 2, "h"),
    ("mulhsu -1 ffffffff", "mulhsu", -1, -1, "h"),
    ("mul 65537 65537", "mul", 65537, 65537, "h"),
    ("sra -1024 4", "sra", -1024, 4, "i"),
    ("srl -1024 4", "srl", -1024, 4, "h"),
    ("sll 1 33", "sll", 1, 33, "h"),
    ("slt -1 1", "slt", -1, 1, "i"),
    ("sltu -1 1", "sltu", -1, 1, "i"),
]
arith_code = "main:\n"
arith_data = ""
for i, (label, op, x, y, fmt) in enumerate(ARITH):
    text = label + " = "
    arith_data += f"l{i}:\n.string {json.dumps(text)}\n"
    arith_code += say(f"l{i}", text)
    arith_code += f"    li t0, {x}\n    li t1, {y}\n    {op} a0, t0, t1\n"
    arith_code += "    call print_i32\n" if fmt == "i" else "    call print_hex\n"
    arith_code += "    call print_nl\n"
arith_code += "    li a0, 0\n    j exit\n"
GUESTS["arith"] = (arith_code, arith_data)

GUESTS["fault"] = ("""
main:
""" + say("m1", "reading past the end of memory\n") + """
    li t0, 0x20000
    lw a0, 0(t0)
    li a0, 0
    j exit
""", """
m1:
.string "reading past the end of memory\\n"
""")

GUESTS["exit3"] = ("""
main:
""" + say("m1", "leaving with 3\n") + """
    li a0, 3
    j exit
""", """
m1:
.string "leaving with 3\\n"
""")

# The bench guest: an xorshift32 stream folded into a checksum, N rounds.
GUESTS["mix"] = ("""
main:
    li s0, 0x2545F491
    li s1, 10000000
    li s2, 0
round:
    slli t0, s0, 13
    xor s0, s0, t0
    srli t0, s0, 17
    xor s0, s0, t0
    slli t0, s0, 5
    xor s0, s0, t0
    add s2, s2, s0
    slli t1, s2, 7
    srli t2, s2, 25
    or s2, t1, t2
    addi s1, s1, -1
    bnez s1, round
""" + say("m1", "mix: ") + """
    mv a0, s2
    call print_hex
    call print_nl
    li a0, 0
    j exit
""", """
m1:
.string "mix: "
""")

HEADER = """// The guest programs, assembled from the RV32IM sources in the app's
// README: each one's code words and its initial data."""


def table(name, kind, items, per_line, fmt):
    lines = [f"pub const {name}: &[{kind}] = &["]
    for i in range(0, len(items), per_line):
        lines.append("    " + " ".join(fmt(x) + "," for x in items[i:i + per_line]))
    lines.append("];")
    return "\n".join(lines)


parts = [HEADER]
for name, (code, data) in GUESTS.items():
    words, d, _ = assemble(code + LIB, data)
    d = bytes(d).rstrip(b"\0")
    parts.append(table(name.upper() + "_CODE", "u32", words, 6, lambda w: f"0x{w:08x}"))
    parts.append(table(name.upper() + "_DATA", "u8", list(d), 12, str))
print("\n\n".join(parts))

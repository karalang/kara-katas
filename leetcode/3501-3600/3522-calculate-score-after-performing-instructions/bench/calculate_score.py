#!/usr/bin/env python3
# LeetCode #3522 bench -- Python: the star
# arm (direct simulation with a visited
# flag per instruction) on 50 programs of
# n = 100000 instructions each, generated
# from the LCG (seed 3522, one continuous
# stream across programs): per instruction
# one draw r, r % 10 == 0 is a "jump" of
# +1..+3 (1 + (r / 10) % 3), otherwise an
# "add" of (r % 21) - 10 -- so about 90%
# adds and the executed path runs to
# roughly 91000 of the 100000 instructions
# before leaving the array. Generation is
# inside the timed region for every
# implementation; each program's score is
# folded into the checksum.


def calculate_score(instructions, values):
    n = len(instructions)
    visited = [False] * n
    i = 0
    score = 0
    while 0 <= i < n and not visited[i]:
        visited[i] = True
        if instructions[i] == "add":
            score += values[i]
            i += 1
        else:
            i += values[i]
    return score


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3522
    check = 0
    for _program in range(50):
        instructions = []
        values = []
        for _i in range(100000):
            seed, r = next_random(seed)
            if r % 10 == 0:
                instructions.append("jump")
                values.append(1 + (r // 10) % 3)
            else:
                instructions.append("add")
                values.append(r % 21 - 10)
        got = calculate_score(instructions, values)
        check = (check * 131 + got + 100000) % 1000000007
    print(f"50 programs: checksum {check}")


if __name__ == "__main__":
    main()

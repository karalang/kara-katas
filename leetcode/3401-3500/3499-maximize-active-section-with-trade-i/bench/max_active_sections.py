#!/usr/bin/env python3
# LeetCode #3499 bench -- Python: the star arm
# (split the bytes on b"1" for the zero-run
# lengths, the largest adjacent pair as the
# trade gain, plus the ones count) on 50 random
# strings of length 100000 (the constraint
# maximum) over the binary alphabet from the LCG
# (seed 3499). Generation is inside the timed
# region. The checksum folds in each answer.


def max_active_sections(s):
    zeros = [len(p) for p in s.split(b"1") if p]
    best = max(
        (a + b for a, b in zip(zeros, zeros[1:])),
        default=0,
    )
    return s.count(49) + best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3499
    check = 0
    for _case in range(50):
        s = bytearray()
        for _i in range(100000):
            seed, r = next_random(seed)
            s.append(48 + r % 2)
        check = (check * 131 + max_active_sections(s)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()

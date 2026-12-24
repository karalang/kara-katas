#!/usr/bin/env python3
# LeetCode #3498 bench -- Python: the star arm
# (one generator sum, each term the 1-based
# index times the reversed-alphabet position
# 122 - ch + 1 over the bytes) on 5000 random
# strings of length 1000 (the constraint
# maximum) over the full alphabet from the LCG
# (seed 3498). Generation is inside the timed
# region. The checksum folds in each answer.


def reverse_degree(s):
    return sum((i + 1) * (122 - ch + 1) for i, ch in enumerate(s))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3498
    check = 0
    for _case in range(5000):
        s = bytearray()
        for _i in range(1000):
            seed, r = next_random(seed)
            s.append(97 + r % 26)
        check = (check * 131 + reverse_degree(s)) % 1000000007
    print(f"5000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

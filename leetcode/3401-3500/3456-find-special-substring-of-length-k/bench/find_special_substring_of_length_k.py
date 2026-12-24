#!/usr/bin/env python3
# LeetCode #3456 bench -- Python: the star arm (a special
# substring is exactly a maximal run of length k, found by
# groupby over the string) on 2000 random strings from the
# LCG: 8000..12000 letters over a/b, k in 14..18 -- long
# enough that a run of exactly k is uncommon, so most cases
# scan the whole string. The checksum folds in each answer.

from itertools import groupby


def has_special_substring(s, k):
    return any(len(list(run)) == k for _letter, run in groupby(s))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3456
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        seed, r = next_random(seed)
        k = 14 + r % 5
        chars = []
        for _v in range(n):
            seed, r = next_random(seed)
            chars.append(chr(ord("a") + r % 2))
        s = "".join(chars)
        check = (check * 131 + (1 if has_special_substring(s, k) else 0)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

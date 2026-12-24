#!/usr/bin/env python3
# LeetCode #1902 bench -- Python: the star arm (predecessor and
# successor depths found with bisect over the sorted inserted
# values) on 40 rounds of a shuffled permutation of 20000 from
# the LCG.
from bisect import bisect_left


def bst_depth(order):
    keys = []
    depths = []
    best = 0
    for v in order:
        i = bisect_left(keys, v)
        d = 1
        if i > 0:
            d = max(d, depths[i - 1] + 1)
        if i < len(keys):
            d = max(d, depths[i] + 1)
        keys.insert(i, v)
        depths.insert(i, d)
        best = max(best, d)
    return best


def main():
    seed = 1902
    check = 0
    for _ in range(40):
        a = list(range(1, 20001))
        i = 19999
        while i > 0:
            seed = (seed * 1103515245 + 12345) % 2147483648
            r1 = seed // 65536
            seed = (seed * 1103515245 + 12345) % 2147483648
            j = (r1 * 32768 + seed // 65536) % (i + 1)
            a[i], a[j] = a[j], a[i]
            i -= 1
        got = bst_depth(a)
        check = (check * 131 + got) % 1000000007
    print(f"40 rounds of 20000 shuffled: checksum {check}")


if __name__ == "__main__":
    main()

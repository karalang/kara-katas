#!/usr/bin/env python3
# LeetCode #1902: Depth of BST Given Insertion Order --
# Python mirror of the star arm: each new value's depth is one
# more than the deeper of its already-inserted predecessor and
# successor, found with bisect over the sorted inserted values.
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def shuffled(seed, n):
    a = list(range(1, n + 1))
    i = n - 1
    while i > 0:
        seed, r1 = next_random(seed)
        seed, r2 = next_random(seed)
        j = (r1 * 32768 + r2) % (i + 1)
        a[i], a[j] = a[j], a[i]
        i -= 1
    return seed, a


def main():
    shown = [
        bst_depth([2, 1, 4, 3]),
        bst_depth([2, 1, 3]),
        bst_depth([1, 2, 3, 4]),
        bst_depth([1]),
        bst_depth([4, 3, 2, 1]),
        bst_depth([4, 2, 6, 1, 3, 5, 7]),
    ]
    print(" ".join(str(k) for k in shown))
    seed = 1902
    seed, big = shuffled(seed, 100000)
    print(f"100000 shuffled: {bst_depth(big)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, order = shuffled(seed, n)
        got = bst_depth(order)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()

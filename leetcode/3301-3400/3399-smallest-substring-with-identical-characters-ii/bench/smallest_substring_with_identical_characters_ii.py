#!/usr/bin/env python3
# LeetCode #3399 bench -- Python: the star arm (binary
# search the limit; a run of length L needs L // (m + 1)
# flips for m >= 2, and m == 1 costs the cheaper
# alternating pattern; runs from itertools.groupby) on
# 200 binary strings of 20000 chars from the LCG, each
# next char flipping with probability 1/3 so runs average
# 3 long, numOps 0..1999. The checksum folds in each
# answer. Generation is inside the timed region.

from itertools import groupby


def min_length(s, num_ops):
    n = len(s)
    if n == 0:
        return 0
    runs = [len(list(group)) for _char, group in groupby(s)]
    alt_flips = sum(1 for i in range(n)
                    if ord(s[i]) - 48 != i % 2)
    alt_flips = min(alt_flips, n - alt_flips)

    def feasible(limit):
        if limit == 1:
            return alt_flips <= num_ops
        needed = 0
        for length in runs:
            needed += length // (limit + 1)
            if needed > num_ops:
                return False
        return True

    lo, hi = 1, n
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3399
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        num_ops = r % 2000
        seed, r = next_random(seed)
        bit = r % 2
        chars = [str(bit)]
        for _i in range(1, 20000):
            seed, r = next_random(seed)
            if r % 3 == 0:
                bit = 1 - bit
            chars.append(str(bit))
        check = (check * 131
                 + min_length("".join(chars), num_ops)) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()

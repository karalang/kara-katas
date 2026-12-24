#!/usr/bin/env python3
# LeetCode #2557: Maximum Number of Integers to Choose
# From a Range II -- Python mirror of the star arm
# (max_count.kara): binary search the largest threshold
# t in [0, n] whose allowed sum -- the arithmetic series
# t(t + 1) / 2 minus the banned values up to t, read off
# the sorted deduplicated banned list and its prefix
# sums -- fits max_sum; the answer is t minus the banned
# count up to t. Output is byte-identical to the star
# arm's.

from bisect import bisect_right
from itertools import accumulate


def max_count(banned, n, max_sum):
    if n <= 0 or max_sum <= 0:
        return 0
    barred = sorted({b for b in banned if 1 <= b <= n})
    prefix = list(accumulate(barred))
    lo, hi = 0, n
    while lo < hi:
        mid = lo + (hi - lo + 1) // 2
        k = bisect_right(barred, mid)
        banned_sum = prefix[k - 1] if k else 0
        if mid * (mid + 1) // 2 - banned_sum <= max_sum:
            lo = mid
        else:
            hi = mid - 1
    return lo - bisect_right(barred, lo)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def wide_random(seed):
    seed, a = next_random(seed)
    seed, b = next_random(seed)
    return seed, a * 32768 + b


def random_case(seed):
    seed, r = next_random(seed)
    if r % 64 == 0:
        seed, r = next_random(seed)
        banned = []
        for _ in range(r % 9):
            seed, w = wide_random(seed)
            banned.append(1 + w % 1000000000)
        seed, w = wide_random(seed)
        return seed, banned, 1000000000, 1 + w % 100000
    seed, r = next_random(seed)
    n = 1 + r % 30
    seed, r = next_random(seed)
    banned = []
    for _ in range(r % 13):
        seed, r = next_random(seed)
        banned.append(1 + r % (n + 5))
    seed, r = next_random(seed)
    if r % 8 == 0:
        seed, max_sum = wide_random(seed)
    else:
        seed, r = next_random(seed)
        max_sum = r % 200
    return seed, banned, n, max_sum


def main():
    shown = [
        max_count([1, 4, 6], 6, 4),
        max_count([4, 3, 5, 6], 7, 18),
        max_count([1, 6, 5], 5, 6),
        max_count([1, 2, 3, 4, 5, 6, 7], 8, 1),
        max_count([11], 7, 50),
        max_count([], 7, 50),
        max_count([1], 1, 1),
        max_count([2], 1, 1),
        max_count([1, 1, 1], 10, 10),
        max_count([5, 4, 3, 2, 1], 10, 100),
        max_count([1000000000], 1000000000, 10),
        max_count([1, 2, 3], 1000000000, 1000000),
        max_count([], 1000000000, 5000050000),
        max_count([1], 10, 0),
        max_count([1], 10, -5),
        max_count([3, 1], 0, 100),
        max_count([2, 4, 6, 8], 9, 20),
        max_count([1000000000, 999999999], 1000000000, 3),
    ]
    print(" ".join(str(v) for v in shown))
    check = 0
    total = 0
    for n in range(1, 10):
        for mask in range(2 ** n):
            banned = [i for i in range(1, n + 1)
                      if (mask >> (i - 1)) & 1]
            for max_sum in [0, 1, 3, 6, 10, 15, 28, 45]:
                got = max_count(banned, n, max_sum)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 8176 combos, {total} chosen in all, "
          f"checksum {check}")
    seed = 2557
    check = 0
    total = 0
    for _ in range(2000):
        seed, banned, n, max_sum = random_case(seed)
        got = max_count(banned, n, max_sum)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} chosen in all, "
          f"checksum {check}")


if __name__ == "__main__":
    main()

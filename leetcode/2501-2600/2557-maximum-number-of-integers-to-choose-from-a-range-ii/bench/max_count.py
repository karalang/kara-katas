#!/usr/bin/env python3
# LeetCode #2557 bench -- Python: the star arm (binary search on the
# threshold against sorted banned prefix sums) on 20
# random cases from the LCG: 1..32768 banned values in
# [1, 10^9] each, n = 10^9, and a max_sum of 10^9..10^15
# in steps of 10^9, so the sort of the banned list is the
# work and the answer runs into the tens of millions.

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


def main():
    seed = 2557
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        banned = []
        for _ in range(1 + r % 100000):
            seed, w = wide_random(seed)
            banned.append(1 + w % 1000000000)
        seed, w = wide_random(seed)
        max_sum = (w % 1000000 + 1) * 1000000000
        got = max_count(banned, 1000000000, max_sum)
        check = (check * 131 + got) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()

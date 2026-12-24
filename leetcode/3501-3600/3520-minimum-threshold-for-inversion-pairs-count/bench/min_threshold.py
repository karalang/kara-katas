#!/usr/bin/env python3
# LeetCode #3520 bench -- Python: the star
# arm (binary search the threshold,
# Fenwick counting of the pairs with
# difference in [1, x], early stop at k)
# on 6 arrays of n = 10000 values in
# 1..=1000000000 from the LCG (seed 3520,
# two draws per value combined as
# (r1 * 32768 + r2) % 1000000000), each
# queried once with k = 12500000
# (n^2 / 8, about half the expected
# positive inversion pairs). Generation
# is inside the timed region; the queries
# dominate it. The checksum folds in each
# answer + 1.

from bisect import bisect_left, bisect_right


def fenwick_add(bit, idx, delta):
    i = idx + 1
    while i < len(bit):
        bit[i] += delta
        i += i & -i


def fenwick_sum(bit, idx):
    total = 0
    i = idx
    while i > 0:
        total += bit[i]
        i -= i & -i
    return total


def count_pairs(nums, vals, x, cap):
    bit = [0] * (len(vals) + 2)
    total = 0
    for v in nums:
        lo = bisect_left(vals, v + 1)
        hi = bisect_right(vals, v + x)
        total += fenwick_sum(bit, hi) - fenwick_sum(bit, lo)
        if total >= cap:
            return total
        fenwick_add(bit, bisect_left(vals, v), 1)
    return total


def min_threshold(nums, k):
    if k < 1 or len(nums) < 2:
        return -1
    vals = sorted(set(nums))
    lo = 1
    hi = vals[-1] - vals[0]
    if hi < 1:
        return -1
    ans = -1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if count_pairs(nums, vals, mid, k) >= k:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3520
    check = 0
    for _a in range(6):
        nums = []
        for _i in range(10000):
            seed, r1 = next_random(seed)
            seed, r2 = next_random(seed)
            nums.append(
                1 + (r1 * 32768 + r2) % 1000000000)
        ans = min_threshold(nums, 12500000)
        check = (check * 131 + ans + 1) % 1000000007
    print(f"6 arrays: checksum {check}")


if __name__ == "__main__":
    main()

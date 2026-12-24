#!/usr/bin/env python3
# LeetCode #3520: Minimum Threshold for
# Inversion Pairs Count -- Python mirror
# of the star arm: binary search the
# threshold x, counting the pairs with
# 1 <= nums[i] - nums[j] <= x (i < j) in
# one left-to-right scan over a Fenwick
# tree of the compressed values seen so
# far (bisect for the [v + 1, v + x]
# slice of the sorted distinct values),
# stopping each count as soon as it
# reaches k.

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


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 8)
    seed, r = next_random(seed)
    k = 1 + r % 30
    return seed, nums, k


def big_case():
    seed = 1234567
    nums = []
    for _i in range(200):
        seed, r = next_random(seed)
        nums.append(1 + r % 1000)
    return nums, 5000


def main():
    cases = [
        ([1, 2, 3, 4, 3, 2, 1], 7),
        ([10, 9, 9, 9, 1], 4),
        ([1], 1),
        ([2, 1], 1),
        ([1, 2], 1),
        ([5, 5, 5], 1),
        ([3, 2, 1], 1),
        ([3, 2, 1], 3),
        ([3, 2, 1], 4),
        ([1000000000, 1], 1),
        ([5, 4, 3, 2, 1], 10),
        ([5, 4, 3, 2, 1], 4),
        ([2, 2, 1, 1], 4),
        ([1, 3, 2], 1),
        ([4, 1, 3, 2], 3),
        ([9, 7, 5, 3, 1], 5),
        ([6, 6, 5, 5, 4], 6),
        ([6, 6, 5, 5, 4], 7),
        ([], 1),
        ([3, 1], 0),
    ]
    shown = [str(min_threshold(nums, k))
             for nums, k in cases]
    print(" ".join(shown))
    big_nums, big_k = big_case()
    print(f"big case: checksum "
          f"{fold_check(0, min_threshold(big_nums, big_k))}")
    # 1000 random cases from the LCG (seed
    # 3520), generated as in random_case.
    seed = 3520
    check = 0
    for _case in range(1000):
        seed, nums, k = random_case(seed)
        check = fold_check(
            check, min_threshold(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

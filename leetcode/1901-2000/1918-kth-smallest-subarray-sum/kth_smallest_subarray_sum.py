#!/usr/bin/env python3
# LeetCode #1918: Kth Smallest Subarray Sum --
# Python mirror of the star arm: binary-search the answer, counting
# subarrays with sum at most a candidate by sliding window (every
# number is positive); the kth smallest sum is the least candidate
# whose count reaches k.


def count_leq(nums, limit):
    left = 0
    total = 0
    count = 0
    for right, x in enumerate(nums):
        total += x
        while total > limit:
            total -= nums[left]
            left += 1
        count += right - left + 1
    return count


def kth_smallest_subarray_sum(nums, k):
    lo = 1
    hi = sum(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if count_leq(nums, mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        kth_smallest_subarray_sum([2, 1, 3], 4),
        kth_smallest_subarray_sum([3, 3, 5, 5], 7),
        kth_smallest_subarray_sum([5], 1),
        kth_smallest_subarray_sum([2, 2], 2),
        kth_smallest_subarray_sum([1], 1),
        kth_smallest_subarray_sum([1, 2, 3], 6),
        kth_smallest_subarray_sum([4, 1], 1),
    ]
    print(" ".join(str(x) for x in shown))
    seed = 1918
    big = []
    for _ in range(20000):
        seed, r = next_random(seed)
        big.append(1 + r % 100)
    print(f"20000 numbers, k=200000: {kth_smallest_subarray_sum(big, 200000)}")
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 20)
        seed, r = next_random(seed)
        k = 1 + r % (n * (n + 1) // 2)
        got = kth_smallest_subarray_sum(nums, k)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

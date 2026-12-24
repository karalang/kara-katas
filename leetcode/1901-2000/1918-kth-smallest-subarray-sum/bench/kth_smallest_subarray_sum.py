#!/usr/bin/env python3
# LeetCode #1918 bench -- Python: the star arm (binary search on the
# answer, sliding-window count) on 50 rounds of 20000 numbers of 1
# to 100 from the LCG, k = 200000.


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


def main():
    seed = 1918
    check = 0
    for _ in range(50):
        nums = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(1 + (seed // 65536) % 100)
        got = kth_smallest_subarray_sum(nums, 200000)
        check = (check * 131 + got) % 1000000007
    print(f"50 rounds of 20000 numbers, k=200000: checksum {check}")


if __name__ == "__main__":
    main()

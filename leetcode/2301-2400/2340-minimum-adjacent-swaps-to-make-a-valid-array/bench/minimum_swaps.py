#!/usr/bin/env python3
# LeetCode #2340 bench -- Python: the star arm (one pass for the
# first minimum and last maximum, crossing saves one swap) on
# 20000 random cases from the LCG: length 1..100, values 1..100.


def minimum_swaps(nums):
    if not nums:
        return 0
    lo = hi = nums[0]
    first_min = last_max = 0
    for i in range(1, len(nums)):
        if nums[i] < lo:
            lo = nums[i]
            first_min = i
        if nums[i] >= hi:
            hi = nums[i]
            last_max = i
    ans = first_min + (len(nums) - 1 - last_max)
    if first_min > last_max:
        ans -= 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2340
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 100)
        got = minimum_swaps(nums)
        check = (check * 131 + got) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

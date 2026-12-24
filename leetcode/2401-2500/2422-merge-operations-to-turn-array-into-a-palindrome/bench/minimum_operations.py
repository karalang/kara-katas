#!/usr/bin/env python3
# LeetCode #2422 bench -- Python: the star arm (two pointers
# carrying segment sums) on 2000 random cases from the LCG:
# 1..1000 elements each, values 1..32768 (the LCG output
# range, capped at 10^6).


def minimum_operations(nums):
    if not nums:
        return 0
    i, j = 0, len(nums) - 1
    left, right = nums[i], nums[j]
    ops = 0
    while i < j:
        if left == right:
            i += 1
            j -= 1
            if i <= j:
                left, right = nums[i], nums[j]
        elif left < right:
            i += 1
            left += nums[i]
            ops += 1
        else:
            j -= 1
            right += nums[j]
            ops += 1
    return ops


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2422
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 1000
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000000)
        got = minimum_operations(nums)
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

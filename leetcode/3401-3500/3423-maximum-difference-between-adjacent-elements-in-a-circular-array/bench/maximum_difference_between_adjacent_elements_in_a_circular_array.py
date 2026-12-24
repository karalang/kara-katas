#!/usr/bin/env python3
# LeetCode #3423 bench -- Python: the star arm
# (adjacent pairs from zip plus the wrap pair) on 100
# arrays from the LCG, each 100000 values in
# -1000..1000, far beyond the constraint box
# (n <= 100, values +-100) so the scan is measurable.
# The checksum folds in each answer. Generation is
# inside the timed region.


def max_adjacent_distance(nums):
    if len(nums) < 2:
        return 0
    inner = max(abs(b - a) for a, b in zip(nums, nums[1:]))
    return max(inner, abs(nums[0] - nums[-1]))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3423
    check = 0
    for _q in range(100):
        nums = []
        for _v in range(100000):
            seed, r = next_random(seed)
            nums.append(r % 2001 - 1000)
        got = max_adjacent_distance(nums)
        check = (check * 131 + got) % 1000000007
    print(f"100 queries: checksum {check}")


if __name__ == "__main__":
    main()

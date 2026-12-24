#!/usr/bin/env python3
# LeetCode #3410 bench -- Python: the star arm (one
# prefix sweep with an adjusted minimum prefix,
# `modified_min` the minimum over seen negative values
# of count * x plus the smallest adjusted prefix) on
# 40 queries from the LCG, each of length 100000 (the
# constraint maximum) with values in -100..100, so about
# half the elements are negative candidates whose
# per-value state is updated. The checksum folds in
# each answer.


def max_subarray_sum(nums):
    if not nums:
        return 0
    ans = max(nums)
    prefix = 0
    min_prefix = 0
    modified_min = 0
    seen = {}
    for num in nums:
        prefix += num
        if prefix - modified_min > ans:
            ans = prefix - modified_min
        if num < 0:
            count, stored = seen.get(num, (0, 0))
            count += 1
            stored = min(stored, min_prefix) + num
            modified_min = min(modified_min, count * num, stored)
            seen[num] = (count, stored)
        if prefix < min_prefix:
            min_prefix = prefix
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3410
    check = 0
    for _ in range(40):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(-100 + r % 201)
        check = (check * 131 + max_subarray_sum(nums)) % 1000000007
    print(f"40 queries: checksum {check}")


if __name__ == "__main__":
    main()

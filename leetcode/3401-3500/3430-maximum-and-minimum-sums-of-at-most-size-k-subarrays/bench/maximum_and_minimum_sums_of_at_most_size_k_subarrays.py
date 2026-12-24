#!/usr/bin/env python3
# LeetCode #3430 bench -- Python: the star arm
# (monotonic-stack contribution counting with the
# length cap counted by inclusion-exclusion) on 12
# arrays from the LCG, each 50000 values in
# -1000..1000 with k = 1000. The checksum folds in
# each answer. Generation is inside the timed
# region.


def tri(t):
    return 0 if t < 0 else (t + 1) * (t + 2) // 2


def count_pairs(left, right, k):
    cap = k - 1
    return tri(cap) - tri(cap - left) - tri(cap - right) + tri(cap - left - right)


def contribution(nums, k, is_min):
    n = len(nums)
    prev_bound = [-1] * n
    next_bound = [n] * n
    stack = []
    for i in range(n):
        while stack and (nums[stack[-1]] >= nums[i] if is_min else nums[stack[-1]] <= nums[i]):
            stack.pop()
        if stack:
            prev_bound[i] = stack[-1]
        stack.append(i)
    stack.clear()
    for i in range(n - 1, -1, -1):
        while stack and (nums[stack[-1]] > nums[i] if is_min else nums[stack[-1]] < nums[i]):
            stack.pop()
        if stack:
            next_bound[i] = stack[-1]
        stack.append(i)
    return sum(
        nums[i] * count_pairs(i - prev_bound[i], next_bound[i] - i, k)
        for i in range(n)
    )


def min_max_subarray_sum(nums, k):
    if k <= 0 or not nums:
        return 0
    kk = min(k, len(nums))
    return contribution(nums, kk, True) + contribution(nums, kk, False)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3430
    check = 0
    for _q in range(12):
        nums = []
        for _v in range(50000):
            seed, r = next_random(seed)
            nums.append(r % 2001 - 1000)
        got = min_max_subarray_sum(nums, 1000)
        check = (check * 131 + got) % 1000000007
    print(f"12 queries: checksum {check}")


if __name__ == "__main__":
    main()

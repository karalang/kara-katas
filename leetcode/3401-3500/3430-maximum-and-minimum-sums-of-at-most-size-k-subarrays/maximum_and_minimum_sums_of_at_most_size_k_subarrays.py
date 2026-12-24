#!/usr/bin/env python3
# LeetCode #3430: Maximum and Minimum Sums of at
# Most Size K Subarrays -- Python mirror of the star
# arm: monotonic-stack contribution counting with
# the length cap counted by inclusion-exclusion
# over triangular numbers. Equal extrema are
# designated to the rightmost occurrence (previous
# boundary strict, next boundary non-strict), so no
# subarray is counted twice. k <= 0 and the empty
# array answer 0; k > n is clamped to n.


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_max_subarray_sum([1, 2, 3], 2),
        min_max_subarray_sum([1, -3, 1], 2),
        min_max_subarray_sum([], 1),
        min_max_subarray_sum([5], 1),
        min_max_subarray_sum([-5], 1),
        min_max_subarray_sum([1, 2, 3], 1),
        min_max_subarray_sum([1, 2, 3], 3),
        min_max_subarray_sum([1, 2, 3], 10),
        min_max_subarray_sum([2, 2, 2], 2),
        min_max_subarray_sum([3, 1, 2], 2),
        min_max_subarray_sum([-1, -2, -3], 2),
        min_max_subarray_sum([0, 0], 2),
        min_max_subarray_sum([4, 1, 5, 2], 2),
        min_max_subarray_sum([1, -3, 1], 3),
        min_max_subarray_sum([7], 0),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 20000 values ((i * i) % 2001) - 1000, k = 100.
    big = [(i * i) % 2001 - 1000 for i in range(20000)]
    print(f"big case: {min_max_subarray_sum(big, 100)}")
    # 2000 random cases: n in 1..60, k in 1..n,
    # values in -1000..1000.
    seed = 3430
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 60
        seed, r = next_random(seed)
        k = 1 + r % n
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 2001 - 1000)
        check = fold_check(check, min_max_subarray_sum(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# LeetCode #3427: Sum of Variable Length Subarrays
# -- Python mirror of the star arm: prefix sums from
# itertools.accumulate (the accumulate the Kara arm
# spells with scan, Kara having no accumulate
# iterator), each subarray read off as a difference
# of two prefix sums. A negative nums[i] starts its
# subarray past its own end, so it contributes 0.

from itertools import accumulate


def subarray_sum(nums):
    prefix = [0, *accumulate(nums)]
    return sum(
        0 if v < 0 else prefix[i + 1] - prefix[max(0, i - v)]
        for i, v in enumerate(nums)
    )


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        subarray_sum([2, 3, 1]),
        subarray_sum([3, 1, 1, 2]),
        subarray_sum([]),
        subarray_sum([1]),
        subarray_sum([5]),
        subarray_sum([0]),
        subarray_sum([-3]),
        subarray_sum([1, 1, 1, 1]),
        subarray_sum([3, 2, 1]),
        subarray_sum([1, 2, 3]),
        subarray_sum([2, -1, 2]),
        subarray_sum([0, 0, 0]),
        subarray_sum([4, 1, 1, 1]),
        subarray_sum([10, 1]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case, beyond the length constraint:
    # 10000 values ((i * i) % 1000) + 1.
    big = [(i * i) % 1000 + 1 for i in range(10000)]
    print(f"big case: {subarray_sum(big)}")
    # 2000 random cases: n in 1..100, values in
    # 1..1000, the constraint box exactly.
    seed = 3427
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        check = fold_check(check, subarray_sum(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

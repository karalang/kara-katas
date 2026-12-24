#!/usr/bin/env python3
# LeetCode #3427 bench -- Python: the star arm
# (prefix sums from itertools.accumulate, each
# subarray a prefix difference) on 200 arrays from
# the LCG, each 50000 values in 1..1000, far beyond
# the constraint box (n <= 100) so the scan is
# measurable. The checksum folds in each answer.
# Generation is inside the timed region.

from itertools import accumulate


def subarray_sum(nums):
    prefix = [0, *accumulate(nums)]
    return sum(
        0 if v < 0 else prefix[i + 1] - prefix[max(0, i - v)]
        for i, v in enumerate(nums)
    )


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3427
    check = 0
    for _q in range(200):
        nums = []
        for _v in range(50000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        got = subarray_sum(nums)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()

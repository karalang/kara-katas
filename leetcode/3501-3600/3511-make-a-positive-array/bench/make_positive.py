#!/usr/bin/env python3
# LeetCode #3511 bench -- Python: the star arm
# (prefix sums via accumulate, collect bad
# length-3/4/5 windows as (right, left)
# intervals, sort, greedy right-end hitting)
# on 20 random cases of 100000 values in
# -1000000000..=1000000000 from the LCG (seed
# 3511; each value combining two LCG outputs).
# Generation is inside the timed region. The
# checksum folds in every answer.
from itertools import accumulate


def make_positive(nums):
    n = len(nums)
    pref = [0] + list(accumulate(nums))
    bad = [
        (start + length - 1, start)
        for length in (3, 4, 5)
        for start in range(n - length + 1)
        if pref[start + length] - pref[start] <= 0
    ]
    bad.sort()
    ops = 0
    last = -1
    for right, left in bad:
        if last < left:
            ops += 1
            last = right
    return ops


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def next_big(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, (hi * 32768 + lo) % 2000000001 - 1000000000


def main():
    seed = 3511
    check = 0
    for _case in range(20):
        nums = []
        for _i in range(100000):
            seed, v = next_big(seed)
            nums.append(v)
        check = (check * 131 + make_positive(nums)) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()

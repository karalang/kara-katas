#!/usr/bin/env python3
# LeetCode #3511: Make a Positive Array --
# Python mirror of the star arm: prefix sums,
# collect every bad length-3/4/5 window as a
# (right, left) interval, sort, and greedily
# hit each uncovered interval at its right end.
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n):
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(r % 11 - 5)
    return seed, nums


def main():
    cases = [
        [-4, 1, 2],
        [0, 0, 0, 0, 0, 0],
        [2, -1, 2],
        [],
        [5],
        [-5, -5],
        [0, 0, 0],
        [-1, -1, -1],
        [1, 1, 1],
        [-10, 0, 11, 4, -10],
        [-2, 1, 2, 0, -1],
        [3, -1, -1, 3],
        [-5, 10, -5, 10, -5],
        [1000000000, -1000000000, 1000000000],
        [-1000000000, 1000000000, -1000000000],
        [0, 0, 0, 0, 0],
        [-1, -1, -1, -1, -1, -1, -1, -1, -1],
    ]
    shown = [make_positive(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    # the big line: 16 values in -5..=5 from the
    # LCG (seed 1234567). 16 keeps the brute
    # arm's subset enumeration feasible on the
    # identical input.
    seed, big = random_nums(1234567, 16)
    print(f"big case: checksum {fold_check(0, make_positive(big))}")
    # 1000 random cases from the LCG (seed 3511):
    # length in 3..=10 drawn first, then values
    # in -5..=5. Small n keeps the brute arm
    # feasible on the identical generation.
    seed = 3511
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 3 + r % 8
        seed, nums = random_nums(seed, n)
        check = fold_check(check, make_positive(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

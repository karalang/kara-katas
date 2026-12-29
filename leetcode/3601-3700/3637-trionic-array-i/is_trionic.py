#!/usr/bin/env python3
# LeetCode #3637: Trionic Array I --
# the star arm mirrored in Python.
# An array is trionic when indices
# 0 < p < q < n - 1 exist with
# nums[0..p] strictly increasing,
# nums[p..q] strictly decreasing and
# nums[q..n - 1] strictly
# increasing; return whether such p
# and q exist.
#
# The turning points are forced: p
# must be where the opening rise
# stops and q where the following
# fall stops, so one scan in three
# phases decides it. Walk i up while
# each step rises; stopping at 0
# means there is no first segment.
# Then walk down while each step
# falls; not moving means there is
# no middle segment, and reaching
# the last index means there is no
# room for the final segment. Then
# walk up again and accept exactly
# when the walk ends at n - 1. An
# array shorter than 4 answers
# False. Output is byte-identical
# to is_trionic.kara.
#


def is_trionic(nums):
    n = len(nums)
    if n < 4:
        return False
    i = 0
    while i + 1 < n and nums[i] < nums[i + 1]:
        i += 1
    if i == 0:
        return False
    p = i
    while i + 1 < n and nums[i] > nums[i + 1]:
        i += 1
    if i == p or i == n - 1:
        return False
    while i + 1 < n and nums[i] < nums[i + 1]:
        i += 1
    return i == n - 1


# ---- test harness
# ------------------------ The first
# two cases are the examples in the
# README: [1, 3, 5, 4, 2, 6] answering
# True and [2, 1, 3] answering False.
# Then extras: the two shortest
# trionic shapes; only increasing and
# only decreasing; up-then-down with
# no final rise and down-then-up; a
# flat step in the middle, first and
# last segments; an extra wiggle
# (up, down, up, down, up); the
# constraint extremes -1000 and 1000;
# all-negative values; all flat; the
# two length-3 shapes; a long trionic
# array with three steps in every
# segment; and the empty and
# singleton arrays, outside the
# constraints, answering False.
# Answers are printed as bits (1 for
# True, 0 for False) space-separated
# on the first line: 1 0 1 1 0 0 0 0 0
# 0 0 0 1 1 0 0 0 1 0 0. Then a big
# case folding the 125 constructed
# cases with x, y and z each in 0..4
# (nums = [x, 2 + y, 4 - z, 1 + x,
# 3 + z], 60 of them trionic). And
# 1000 random cases from the LCG
# (seed 3637): each case first draws
# a kind; kind 0 builds a trionic
# array from three segment lengths
# each uniform in 1..3 steps, a start
# uniform in -2..2 and step sizes
# uniform in 1..3 (up, then down,
# then up), while kind 1 draws a
# length uniform in 3..9 and values
# uniform in -3..3. Every checksum
# folds an answer bit as check =
# (check * 131 + bit) % 1000000007.


def bit(b):
    return 1 if b else 0


def fold(check, got):
    return (check * 131 + got) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    kind = rng.next() % 2
    if kind == 0:
        a = 1 + rng.next() % 3
        b = 1 + rng.next() % 3
        c = 1 + rng.next() % 3
        cur = rng.next() % 5 - 2
        nums = [cur]
        for _i in range(a):
            cur += 1 + rng.next() % 3
            nums.append(cur)
        for _i in range(b):
            cur -= 1 + rng.next() % 3
            nums.append(cur)
        for _i in range(c):
            cur += 1 + rng.next() % 3
            nums.append(cur)
        return nums
    n = 3 + rng.next() % 7
    nums = []
    for _i in range(n):
        nums.append(rng.next() % 7 - 3)
    return nums


def constructed_case(x, y, z):
    return [x, 2 + y, 4 - z, 1 + x, 3 + z]


def main():
    cases = [
        [1, 3, 5, 4, 2, 6],
        [2, 1, 3],
        [1, 5, 3, 7],
        [1, 2, 1, 2],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [1, 2, 3, 2, 1],
        [3, 2, 1, 2, 3],
        [1, 3, 2, 2, 4],
        [1, 2, 2, 1, 2],
        [1, 3, 2, 4, 4],
        [1, 2, 3, 2, 3, 2, 3],
        [-1000, 1000, 0, 1000],
        [-5, -2, -4, 0],
        [0, 0, 0, 0],
        [1, 2, 1],
        [2, 1, 2],
        [1, 2, 3, 4, 3, 2, 1, 2, 3],
        [],
        [7],
    ]
    shown = []
    for c in cases:
        shown.append(str(bit(is_trionic(c))))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nums = constructed_case(x, y, z)
                big = fold(big,
                           bit(is_trionic(nums)))
    print(f"big case: checksum {big}")
    rng = Lcg(3637)
    check = 0
    for _case in range(1000):
        nums = random_case(rng)
        check = fold(check,
                     bit(is_trionic(nums)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

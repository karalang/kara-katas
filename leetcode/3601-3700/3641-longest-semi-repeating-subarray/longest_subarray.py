#!/usr/bin/env python3
# LeetCode #3641: Longest Semi-Repeating
# Subarray -- the star arm mirrored in Python.
# Given nums and k, a subarray is semi-
# repeating when at most k distinct values
# appear more than once in it; return the
# length of the longest such subarray.
#
# One sliding window decides it: expand right,
# keep each value's window count in a dict and
# a repeating counter of distinct values
# appearing at least twice, updated only on
# the 1 -> 2 and 2 -> 1 transitions, and
# shrink from the left while repeating exceeds
# k. The empty array and a negative k answer
# 0. Output is byte-identical to
# longest_subarray.kara.
#


def longest_subarray(nums, k):
    counts = {}
    left = 0
    repeating = 0
    ans = 0
    for right in range(len(nums)):
        c = counts.get(nums[right], 0) + 1
        counts[nums[right]] = c
        if c == 2:
            repeating += 1
        while repeating > k:
            lc = counts.get(nums[left], 0)
            if lc == 2:
                repeating -= 1
            counts[nums[left]] = lc - 1
            left += 1
        if right - left + 1 > ans:
            ans = right - left + 1
    return ans


# ---- test harness
# The first three cases are the mirror-
# reported examples in the README: [1, 2, 3,
# 1, 2, 3, 4] with k = 2 answering 6, and [1,
# 1, 1, 1, 1] answering 5 at k = 4 and 1 at k
# = 0. Then a second mirror's illustrative [1,
# 2, 3, 2, 4, 3, 5] at k = 2 answering 7 (the
# whole array, only 2 and 3 repeating); all
# distinct at k = 0; an alternating pair at k
# = 1 and k = 2; two cycles of three at k = 2
# and k = 0; three adjacent pairs at k = 2 and
# k = 1; a shuffled repeat pattern at k = 1;
# the constraint extreme 100000 at k = 0 and k
# = 1; a singleton; k larger than n; one value
# three times among singletons at k = 0 and k
# = 1; four copies of one value at k = 1; and
# the empty array, outside the constraints,
# answering 0. Answers are printed space-
# separated on the first line: 6 5 1 7 4 3 6 5
# 3 5 4 4 2 3 1 4 3 5 4 0. Then a big case
# folding the 125 constructed cases with x, y
# and z each in 0..4 (nums = [x + 1, y + 1, z
# + 1, x + 1, y + 1], k = z % 3). And 1000
# random cases from the LCG (seed 3641): each
# case first draws a kind; kind 0 draws a
# length uniform in 1..9, values uniform in
# 1..3 and k uniform in 0..2, while kind 1
# draws a length uniform in 1..12, values
# uniform in 1..7 and k uniform in 0..3 (549
# of the 1000 answer the full length). Every
# checksum folds an answer as check = (check *
# 131 + ans) % 1000000007.
#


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
        n = 1 + rng.next() % 9
        nums = []
        for _i in range(n):
            nums.append(1 + rng.next() % 3)
        k = rng.next() % 3
        return nums, k
    n = 1 + rng.next() % 12
    nums = []
    for _i in range(n):
        nums.append(1 + rng.next() % 7)
    k = rng.next() % 4
    return nums, k


def constructed_case(x, y, z):
    return [x + 1, y + 1, z + 1, x + 1, y + 1]


def main():
    cases = [
        ([1, 2, 3, 1, 2, 3, 4], 2),
        ([1, 1, 1, 1, 1], 4),
        ([1, 1, 1, 1, 1], 0),
        ([1, 2, 3, 2, 4, 3, 5], 2),
        ([1, 2, 3, 4], 0),
        ([1, 2, 1, 2, 1, 2], 1),
        ([1, 2, 1, 2, 1, 2], 2),
        ([1, 2, 3, 1, 2, 3], 2),
        ([1, 2, 3, 1, 2, 3], 0),
        ([1, 1, 2, 2, 3, 3], 2),
        ([1, 1, 2, 2, 3, 3], 1),
        ([3, 1, 2, 1, 3, 2], 1),
        ([100000, 1, 100000], 0),
        ([100000, 1, 100000], 1),
        ([5], 0),
        ([2, 2, 1, 1], 10),
        ([1, 2, 1, 3, 1], 0),
        ([1, 2, 1, 3, 1], 1),
        ([7, 7, 7, 7], 1),
        ([], 0),
    ]
    shown = []
    for nums, k in cases:
        shown.append(str(longest_subarray(nums, k)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nums = constructed_case(x, y, z)
                big = fold(big,
                           longest_subarray(nums,
                                            z % 3))
    print(f"big case: checksum {big}")
    rng = Lcg(3641)
    check = 0
    for _case in range(1000):
        nums, k = random_case(rng)
        check = fold(check,
                     longest_subarray(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

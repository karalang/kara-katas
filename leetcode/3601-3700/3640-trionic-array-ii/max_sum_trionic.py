#!/usr/bin/env python3
# LeetCode #3640: Trionic Array II --
# the star arm mirrored in Python. A
# trionic subarray nums[l...r] has
# indices l < p < q < r with nums[l...p]
# strictly increasing, nums[p...q]
# strictly decreasing and nums[q...r]
# strictly increasing; return the
# maximum sum of any trionic subarray,
# or the sentinel -400000000000000 when
# none exists (outside the constraints,
# which guarantee one).
#
# One pass keeps the best sum ending at
# the previous element in each phase --
# up1 (increasing), down (increase then
# decrease) and up2 (complete) -- each
# with a reachable flag. A rising step
# starts or extends up1 and completes or
# extends up2; a falling step starts or
# extends down; a flat step kills every
# phase. The answer is the best up2
# seen. Output is byte-identical to
# max_sum_trionic.kara.


NEG = -400000000000000


def max_sum_trionic(nums):
    if len(nums) < 4:
        return NEG
    ans = NEG
    up1 = down = up2 = 0
    has_up1 = has_down = has_up2 = False
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            new_up2 = NEG
            new_has_up2 = False
            if has_down:
                new_up2 = max(new_up2,
                              down + nums[i])
                new_has_up2 = True
            if has_up2:
                new_up2 = max(new_up2,
                              up2 + nums[i])
                new_has_up2 = True
            cand = nums[i - 1] + nums[i]
            if has_up1:
                cand = max(cand, up1 + nums[i])
            up1 = cand
            has_up1 = True
            has_down = False
            up2 = new_up2
            has_up2 = new_has_up2
            if has_up2:
                ans = max(ans, up2)
        elif nums[i] < nums[i - 1]:
            new_down = NEG
            new_has_down = False
            if has_up1:
                new_down = max(new_down,
                               up1 + nums[i])
                new_has_down = True
            if has_down:
                new_down = max(new_down,
                               down + nums[i])
                new_has_down = True
            down = new_down
            has_down = new_has_down
            has_up1 = False
            has_up2 = False
        else:
            has_up1 = False
            has_down = False
            has_up2 = False
    return ans


# ---- test harness
# ------------------------
# The first two cases are the examples
# in the README: [0, -2, -1, -3, 0, 2,
# -1] answering -4 and [1, 4, 2, 7]
# answering 14. Then extras: a long
# trionic array taken whole; all-
# negative values; only increasing and
# only decreasing; a flat step in the
# middle segment; the constraint
# extremes -1000000000 and 1000000000; a
# best subarray that trims a leading
# peak, one that trims both ends, and
# one in the middle; negative values
# with a positive best; all flat; a
# length-3 array; two trionic blocks
# where the second wins; the empty and
# singleton arrays; a valley-first
# shape; an all-negative shortest shape;
# and large positive values. Answers are
# printed space-separated on the first
# line, with none for the no-trionic
# sentinel: -4 14 21 -10 none none none
# 1000000000 10 14 11 2 none none 24
# none none 8 -24 75. Then a big case
# folding the 125 constructed cases with
# x, y and z each in 0..4 (nums = [x, 2
# + y, 4 - z, 1 + x, 3 + z], 69 of them
# trionic). And 1000 random cases from
# the LCG (seed 3640): each case first
# draws a kind; kind 0 builds a trionic
# array from three segment lengths each
# uniform in 1..3 steps, a start uniform
# in -2..2 and step sizes uniform in
# 1..3 (up, then down, then up), while
# kind 1 draws a length uniform in 4..10
# and values uniform in -3..3. Every
# checksum folds an answer as check =
# (check * 131 + answer +
# 400000000000000) % 1000000007, so the
# sentinel folds as zero and every
# folded term is nonnegative.


def show(got):
    return "none" if got == NEG else str(got)


def fold(check, got):
    return (check * 131 + got
            + 400000000000000) % 1000000007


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
    n = 4 + rng.next() % 7
    nums = []
    for _i in range(n):
        nums.append(rng.next() % 7 - 3)
    return nums


def constructed_case(x, y, z):
    return [x, 2 + y, 4 - z, 1 + x, 3 + z]


def main():
    cases = [
        [0, -2, -1, -3, 0, 2, -1],
        [1, 4, 2, 7],
        [1, 3, 5, 4, 2, 6],
        [-5, -1, -4, 0],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [1, 3, 2, 2, 4],
        [-1000000000, 1000000000, 0,
         1000000000],
        [5, 1, 4, 2, 3],
        [2, 5, 1, 4, 3, 6],
        [1, 4, 2, 3, 1, 5],
        [-2, 3, -1, 2, -3, 4],
        [0, 0, 0, 0],
        [1, 4, 2],
        [1, 4, 2, 7, 6, 9],
        [],
        [7],
        [3, 1, 2, 0, 5],
        [-10, -5, -8, -1],
        [10, 20, 5, 15, 25],
    ]
    shown = []
    for c in cases:
        shown.append(show(max_sum_trionic(c)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nums = constructed_case(x, y, z)
                big = fold(big,
                           max_sum_trionic(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3640)
    check = 0
    for _case in range(1000):
        nums = random_case(rng)
        check = fold(check,
                     max_sum_trionic(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

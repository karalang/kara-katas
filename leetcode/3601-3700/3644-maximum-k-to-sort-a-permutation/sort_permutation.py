#!/usr/bin/env python3
# LeetCode #3644: Maximum K to Sort a
# Permutation -- the star arm mirrored in
# Python. nums is a permutation of 0..n - 1;
# two positions may be swapped only when the
# values sitting there have bitwise AND
# exactly k; return the largest k for which
# the permutation can be sorted, answering 0
# when it is already sorted.
#
# The answer is the AND of all misplaced
# values: a feasible k for an unsorted
# permutation must be a submask of every
# misplaced value (a legal swap a & b == k
# forces k inside both values, values not
# containing k are isolated in the swap
# graph, and the value k joins all
# k-containing values into one component),
# and that AND is itself feasible. Output is
# byte-identical to sort_permutation.kara.
#


def sort_permutation(nums):
    ans = 0
    found = False
    for i in range(len(nums)):
        if nums[i] != i:
            if found:
                ans = ans & nums[i]
            else:
                ans = nums[i]
                found = True
    return ans if found else 0


# ---- test harness
# The first three cases are the examples in
# the README: [0, 3, 2, 1] answering 1, [0,
# 1, 3, 2] answering 2 and [3, 2, 1, 0]
# answering 0. Then extras: already sorted;
# the singleton [0]; the swap [1, 0]; the
# cycle [0, 2, 1]; adjacent swaps (4, 5),
# (3, 7), (5, 1), (12, 13) and (6, 7) in
# otherwise sorted arrays, answering the AND
# of the swapped pair; [0, 1, 2, 3, 4, 7, 6,
# 5], whose misplaced values are 7 and 5;
# the reversal and the left rotation of
# 0..7, both answering 0; [0, 7, 2, 3, 4, 5,
# 6, 1], whose misplaced values are 7 and
# 1; [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 10, 9],
# whose misplaced values are 11 and 9; two
# disjoint swaps [2, 3, 0, 1]; the sorted
# pair [0, 1]; and the empty array, outside
# the constraints, answering 0. Answers are
# printed space-separated on the first line:
# 1 2 0 0 0 0 0 4 3 1 5 0 0 1 12 6 9 0 0 0.
# Then a big case folding 125 constructed
# permutations of 0..5: for x, y and z each
# in 0..4, perm_from_index(x * 25 + y * 5 +
# z, 6) picks entries from the remaining
# list by mixed-radix digits, giving 125
# distinct permutations. And 1000 random
# cases from the LCG (seed 3644): each case
# first draws a kind; kind 0 draws a length
# uniform in 4..7 and shuffles the whole
# permutation Fisher-Yates style, while kind
# 1 draws a length uniform in 8..12, picks
# an aligned block of 4 positions starting
# at a multiple of 4, and shuffles only that
# block (259 of the 1000 answer above 0; 524
# have length at most 7). Every checksum
# folds an answer as check = (check * 131 +
# ans) % 1000000007.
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


def shuffle_range(nums, lo, length, rng):
    i = length - 1
    while i > 0:
        j = rng.next() % (i + 1)
        nums[lo + i], nums[lo + j] = \
            nums[lo + j], nums[lo + i]
        i -= 1


def random_case(rng):
    kind = rng.next() % 2
    if kind == 0:
        n = 4 + rng.next() % 4
        nums = list(range(n))
        shuffle_range(nums, 0, n, rng)
        return nums
    n = 8 + rng.next() % 5
    nums = list(range(n))
    lo = (rng.next() % (n // 4)) * 4
    shuffle_range(nums, lo, 4, rng)
    return nums


def perm_from_index(t, n):
    avail = list(range(n))
    out = []
    m = n
    while m > 0:
        idx = t % m
        t = t // m
        out.append(avail[idx])
        avail = [avail[i] for i in range(len(avail))
                 if i != idx]
        m -= 1
    return out


def constructed_case(x, y, z):
    return perm_from_index(x * 25 + y * 5 + z, 6)


def main():
    cases = [
        [0, 3, 2, 1],
        [0, 1, 3, 2],
        [3, 2, 1, 0],
        [0, 1, 2, 3],
        [0],
        [1, 0],
        [0, 2, 1],
        [0, 1, 2, 3, 5, 4],
        [0, 1, 2, 7, 4, 5, 6, 3],
        [0, 5, 2, 3, 4, 1],
        [0, 1, 2, 3, 4, 7, 6, 5],
        [7, 6, 5, 4, 3, 2, 1, 0],
        [1, 2, 3, 4, 5, 6, 7, 0],
        [0, 7, 2, 3, 4, 5, 6, 1],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 12, 14, 15],
        [0, 1, 2, 3, 4, 5, 7, 6],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 10, 9],
        [2, 3, 0, 1],
        [0, 1],
        [],
    ]
    shown = []
    for nums in cases:
        shown.append(str(sort_permutation(nums)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nums = constructed_case(x, y, z)
                big = fold(big,
                           sort_permutation(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3644)
    check = 0
    for _case in range(1000):
        nums = random_case(rng)
        check = fold(check,
                     sort_permutation(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

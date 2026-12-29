#!/usr/bin/env python3
# LeetCode #3627: Maximum Median Sum of
# Subsequences of Size 3 -- the star arm
# mirrored in Python. Partition the
# array into triples and maximize the
# sum of the triple medians.
#
# Sort a copy ascending; with n = 3k the
# k smallest elements are the
# sacrificial below-median elements, and
# the medians are the elements at
# indices k, k + 2, ..., n - 2. A length
# that is not a multiple of 3 answers 0.
# Output is byte-identical to
# median_sum.kara.


def median_sum(nums):
    if len(nums) % 3 != 0:
        return 0
    ordered = sorted(nums)
    return sum(ordered[len(nums) // 3::2])


# ---- test harness
# ------------------------
# The first two cases are the examples
# in the README: [2, 1, 3, 2, 1, 3]
# answering 5 and [1, 1, 10, 10, 10, 10]
# answering 20. Then extras: no
# elements; lengths 1, 2 and 4, none a
# multiple of 3, answering 0; a single
# triple out of order; three equal
# values; 1..6 and 6..1; interleaved
# small and large values; three 10s with
# three 1s, both ways round; three
# copies of the 10^9 ceiling; two 1s
# with one ceiling value; ceiling values
# alternating with 1s; 1..9 and 9..1;
# nine 5s; the triple [1, 2, 9] repeated
# three times; 1..12; five 2s with a 9;
# one 1 with five 9s; and 8s alternating
# with 1s over nine elements. Answers
# are printed space-separated on the
# first line: 5 20 0 0 0 0 2 7 8 8 102
# 11 101 1000000000 1 1000000001 18 18
# 15 13 32 4 18 17. Then a big case
# folding the answers of 60 constructed
# arrays: for a in 1..15 and g in 1..4,
# the 3g values ((i * 29 + a * 17 + g *
# 7) % 23) + 1 for i below 3g. And 1000
# random cases from the LCG (seed 3627):
# k uniform in 1..3, so n = 3k is 3, 6
# or 9, values uniform in 1..12, so ties
# recur. Every checksum folds an answer
# as check = (check * 131 + got) %
# 1000000007, folding a negative residue
# back by adding the modulus.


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
    k = 1 + rng.next() % 3
    return [1 + rng.next() % 12
            for _i in range(3 * k)]


def main():
    cases = [
        [2, 1, 3, 2, 1, 3],
        [1, 1, 10, 10, 10, 10],
        [],
        [5],
        [1, 2],
        [1, 2, 3, 4],
        [3, 1, 2],
        [7, 7, 7],
        [1, 2, 3, 4, 5, 6],
        [6, 5, 4, 3, 2, 1],
        [1, 100, 2, 99, 3, 98],
        [10, 10, 10, 1, 1, 1],
        [1, 1, 1, 100, 100, 100],
        [1000000000, 1000000000,
            1000000000],
        [1, 1, 1000000000],
        [1000000000, 1, 1000000000,
            1, 1000000000, 1],
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [5, 5, 5, 5, 5, 5, 5, 5, 5],
        [1, 2, 9, 1, 2, 9, 1, 2, 9],
        [1, 2, 3, 4, 5, 6, 7, 8, 9,
            10, 11, 12],
        [2, 2, 2, 2, 2, 9],
        [1, 9, 9, 9, 9, 9],
        [8, 1, 8, 1, 8, 1, 8, 1, 8],
    ];
    print(" ".join(str(median_sum(c))
                   for c in cases))
    big = 0
    for a in range(1, 16):
        for g in range(1, 5):
            nums = [(i * 29 + a * 17
                     + g * 7) % 23 + 1
                    for i in range(3 * g)]
            big = fold(big, median_sum(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3627)
    check = 0
    for _case in range(1000):
        check = fold(check,
                     median_sum(random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

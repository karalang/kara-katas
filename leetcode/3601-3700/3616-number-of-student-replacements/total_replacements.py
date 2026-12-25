#!/usr/bin/env python3
# LeetCode #3616: Number of Student
# Replacements -- the star arm
# mirrored in Python. Students
# arrive in order with the given
# ranks, a lower rank being better;
# the first student is selected by
# default, and a replacement occurs
# whenever a student with a strictly
# better rank than the current
# selection arrives. Return the
# total number of replacements.
#
# The ranks after the first are
# folded into a (current best,
# replacements) pair exactly as in
# total_replacements.kara: a
# strictly better rank replaces the
# best and increments the count, a
# worse or tied rank leaves the pair
# alone, and the empty array answers
# 0. Output is byte-identical to
# total_replacements.kara.


def total_replacements(ranks):
    if not ranks:
        return 0
    state = (ranks[0], 0)
    for x in ranks[1:]:
        if x < state[0]:
            state = (x, state[1] + 1)
    return state[1]


# ---- test harness
# ------------------------
# The first two cases are the
# examples in the README: [4, 1, 2]
# = 1 and [2, 2, 3] = 0. Then
# extras: the empty array (outside
# the constraints, answered 0 by
# every arm), a single student,
# strictly decreasing and strictly
# increasing ranks, all-equal ranks,
# a tie with the selected rank after
# a replacement (strictly better is
# required, so no second
# replacement), two scattered
# replacements, one replacement
# followed by worse ranks, the upper
# rank bound 100000 with a drop to
# 99999 and then to 1, rank 1
# arriving first and never being
# beaten, paired ties stepping down,
# an alternating array whose every
# dip is a new record, and ties
# exactly at each record rank.
# Answers are printed space-
# separated on the first line. Then
# a big case: 200 cases built by
# construction from the LCG (seed
# 3616), each 200 ranks drawn as
# draw % 1000 + 1. And 1000 random
# cases from the LCG (seed 3616):
# arrays of 0..12 ranks drawn as
# draw % 10 + 1, so ties and records
# both recur. Every checksum folds
# an answer as check = (check * 131
# + ans + 1) % 1000000007.


def fold(check, ans):
    return (check * 131 + ans + 1) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(rng, n, modulus):
    ranks = []
    for _ in range(n):
        ranks.append(rng.next() % modulus + 1)
    return ranks


def big_case(rng):
    return gen_case(rng, 200, 1000)


def random_case(rng):
    n = rng.next() % 13
    return gen_case(rng, n, 10)


def main():
    cases = [
        [4, 1, 2],
        [2, 2, 3],
        [],
        [1],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [3, 3, 3],
        [2, 1, 1],
        [5, 2, 6, 1, 3],
        [3, 1, 4, 2],
        [100000, 99999, 100000, 1],
        [1, 100000],
        [7, 7, 6, 6, 5],
        [10, 9, 10, 8, 10, 7],
        [4, 3, 2, 2, 1, 1],
    ]
    print(" ".join(str(total_replacements(c))
                   for c in cases))
    rng = Lcg(3616)
    big = 0
    for _ in range(200):
        big = fold(big,
                   total_replacements(
                       big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3616)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     total_replacements(
                         random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# LeetCode #3647: Maximum Weight in Two
# Bags -- the star arm mirrored in Python.
# Given item weights and two bag capacities
# w1 and w2, each item goes into at most
# one bag (or stays unpacked) and neither
# bag's total may pass its capacity; return
# the maximum total weight packed into the
# two bags. Constraints:
# 1 <= len(weights) <= 100,
# 1 <= weights[i] <= 100, 1 <= w1, w2 <= 300.
#
# The state is the pair of bag loads: a flat
# (w1 + 1) x (w2 + 1) grid of reachable load
# pairs (a, b), starting from only (0, 0).
# Each item x extends every reachable pair
# to (a + x, b) and (a, b + x) when those
# fit, and skipping it keeps the pair.
# Scanning both loads downward makes the
# update in-place safe, as in 0/1 knapsack:
# both targets have a strictly larger load
# in one bag, so they were already scanned
# as sources for this item. The answer is
# the largest a + b over reachable pairs.
# Output is byte-identical to
# max_weight.kara.
#


def max_weight(weights, w1, w2):
    stride = w2 + 1
    dp = [False] * ((w1 + 1) * stride)
    dp[0] = True
    for x in weights:
        for a in range(w1, -1, -1):
            for b in range(w2, -1, -1):
                if dp[a * stride + b]:
                    if a + x <= w1:
                        dp[(a + x) * stride + b] = True
                    if b + x <= w2:
                        dp[a * stride + b + x] = True
    best = 0
    for a in range(w1 + 1):
        for b in range(w2 + 1):
            if dp[a * stride + b] and a + b > best:
                best = a + b
    return best


# ---- test harness
# The first three cases are the examples:
# [1, 4, 3, 2] with capacities 5 and 4
# answering 9 (3 + 2 in bag 1, 4 in bag 2,
# the 1 unpacked), [3, 6, 4, 8] with 9 and
# 7 answering 15 (8 in bag 1, 3 + 4 in
# bag 2), and [5, 7] with 2 and 3 answering
# 0 (nothing fits either bag). Then extras
# in order: a single item that fits exactly
# ([1], 1, 1 -> 1) and one that fits
# neither bag ([2], 1, 1 -> 0); an item
# filling bag 1 exactly ([10], 10, 1 ->
# 10); the greedy trap [4, 4, 3, 2] with
# 5 and 5, where taking both 4s gives 8 but
# 3 + 2 and 4 gives 9; everything packing
# exactly ([1, 2, 3], 3, 3 -> 6 and
# [1, 2, 3, 4], 5, 5 -> 10); three 5s with
# 10 and 5 packing all 15, but with 9 and 9
# only two of them, 10; a heavy item plus
# two light ones ([100, 1, 1], 100, 2 ->
# 102); three 100s at the capacity ceiling
# ([100, 100, 100], 300, 300 -> 300, all in
# one bag); four 7s with 14 and 13 packing
# three, 21; [2, 3, 7, 8] packing all 20 at
# 10 and 10 but only 17 at 9 and 9 (2 + 7
# and 8, the 3 left out); five 1s with 2
# and 2 packing four; [30, 40, 50] with 60
# and 60 packing 40 + 50 across the bags,
# 90; and [6, 10, 15] with 15 and 15
# packing 10 + 15, 25. Answers are printed
# space-separated on the first line: 9 15 0
# 1 0 10 9 6 10 15 10 102 300 21 20 17 4
# 90 25. Then a big case folding the 125
# constructed cases with x, y and z each in
# 0..4: 12 items with weights
# 1 + (11x + 7y + 5z + 13i + 3i^2) % 17 for
# i in 0..12, capacities w1 = 18 + 4x + 2y
# and w2 = 16 + 5z + y, so the total weight
# (about 108) far passes the combined
# capacity (34..82) and the packing choice
# is real, while 12 items keep the brute
# arm's 3^12 assignments feasible. And 1000
# random cases from the LCG (seed 3647):
# each case draws n = 1 + draw % 10 items,
# then n weights 1 + draw % 15, then
# w1 = 1 + draw % 30 and w2 = 1 + draw %
# 30, in that order, so every arm including
# the brute arm stays feasible; 15 of the
# 1000 answers are 0, 300 fill both bags
# exactly, and 679 leave some weight
# unpacked. Every checksum folds an answer
# as check = (check * 131 + ans) %
# 1000000007.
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
    n = 1 + rng.next() % 10
    weights = [1 + rng.next() % 15
               for _ in range(n)]
    w1 = 1 + rng.next() % 30
    w2 = 1 + rng.next() % 30
    return weights, w1, w2


def constructed_case(x, y, z):
    weights = [
        1 + (x * 11 + y * 7 + z * 5
             + i * 13 + i * i * 3) % 17
        for i in range(12)
    ]
    return weights, 18 + x * 4 + y * 2, \
        16 + z * 5 + y


def main():
    cases = [
        ([1, 4, 3, 2], 5, 4),
        ([3, 6, 4, 8], 9, 7),
        ([5, 7], 2, 3),
        ([1], 1, 1),
        ([2], 1, 1),
        ([10], 10, 1),
        ([4, 4, 3, 2], 5, 5),
        ([1, 2, 3], 3, 3),
        ([1, 2, 3, 4], 5, 5),
        ([5, 5, 5], 10, 5),
        ([5, 5, 5], 9, 9),
        ([100, 1, 1], 100, 2),
        ([100, 100, 100], 300, 300),
        ([7, 7, 7, 7], 14, 13),
        ([2, 3, 7, 8], 10, 10),
        ([2, 3, 7, 8], 9, 9),
        ([1, 1, 1, 1, 1], 2, 2),
        ([30, 40, 50], 60, 60),
        ([6, 10, 15], 15, 15),
    ]
    shown = []
    for weights, w1, w2 in cases:
        shown.append(
            str(max_weight(weights, w1, w2)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                weights, w1, w2 = \
                    constructed_case(x, y, z)
                big = fold(
                    big,
                    max_weight(weights, w1, w2))
    print(f"big case: checksum {big}")
    rng = Lcg(3647)
    check = 0
    for _case in range(1000):
        weights, w1, w2 = random_case(rng)
        check = fold(
            check, max_weight(weights, w1, w2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# LeetCode #3621: Number of Integers
# With Popcount-Depth Equal to K I --
# the star arm mirrored in Python.
# Count the integers in [1, n] whose
# popcount-depth -- steps of
# repeatedly replacing x by
# popcount(x) until reaching 1 -- is
# exactly k.
#
# For x > 1, depth(x) = 1 +
# depth(popcount(x)), so count the
# numbers in [1, n] with popcount c
# for every c with depth(c) = k - 1:
# walking n's bits from the top, each
# set bit at position pos branches to
# C(pos, c - ones) completions, and n
# itself adds 1 when its popcount is
# c. Binomials come from a flat Pascal
# table. k = 0 answers 1 (only x = 1);
# for k = 1 the popcount-1 count
# includes x = 1, so 1 is subtracted.
# Degenerate inputs answer 0. Output
# is byte-identical to
# popcount_depth.kara.
#


def star_depth_small(c):
    d = 0
    while c != 1:
        c = c.bit_count()
        d += 1
    return d


def popcount_depth(n, k):
    if n < 1 or k < 0:
        return 0
    if k == 0:
        return 1
    bits = n.bit_length()
    w = bits + 1
    comb = [0] * (w * w)
    for i in range(w):
        comb[i * w] = 1
        comb[i * w + i] = 1
        for j in range(1, i):
            comb[i * w + j] = (comb[(i - 1) * w + j - 1]
                               + comb[(i - 1) * w + j])
    ans = 0
    for c in range(1, w):
        if star_depth_small(c) != k - 1:
            continue
        ones = 0
        pos = bits
        while pos > 0:
            pos -= 1
            if (n >> pos) & 1 == 1:
                need = c - ones
                if 0 <= need <= pos:
                    ans += comb[pos * w + need]
                ones += 1
                if ones > c:
                    break
        if ones == c:
            ans += 1
    if k == 1:
        ans -= 1
    return ans


# ---- test harness
# ------------------------
# The first two cases are the examples
# in the README: (4, 1) answering 2 (2
# and 4) and (7, 2) answering 3 (3, 5
# and 6). Then extras: n = 1 at k = 0,
# 1 and 5 (only 1 has depth 0); (2, 1)
# and (3, 2); (4, 2), where only 3
# qualifies; (7, 3), where only 7
# qualifies, and (7, 1); (8, 1), the
# powers 2, 4, 8; (15, 2) and (15, 3);
# (16, 1); (31, 3) and (31, 4), the
# latter 0 because depth 4 first
# occurs at 127; (127, 4), (128, 4)
# and (255, 4); (100, 2), (100, 3),
# (1000, 3) and (1000, 4); (100000, 3)
# and (100000, 4); and the degenerate
# inputs -- n = 0, n negative, k
# negative, and k = 6, past every
# attainable depth -- all answering 0.
# Answers are printed space-separated
# on the first line: 2 3 1 0 0 1 1 1 1
# 2 3 7 4 4 11 0 1 1 8 47 46 586 113
# 52330 25499 0 0 0 0. The structured
# cases stay at n <= 100000 so the
# brute arm, which iterates every x in
# [1, n], finishes the shared harness;
# the 10^15 ceiling is covered by the
# differential's constraint-scale
# properties and by the bench. Then a
# big case folding 100 constructed
# cases (i in 0..100: n = 3000 + 271 *
# i, so n runs to 32829, and k = i %
# 6, cycling through every k in the
# constraint range). And 1000 random
# cases from the LCG (seed 3621): n
# uniform in 1..5000 and k uniform in
# 0..5, so depth 4 occurs (it first
# appears at n = 127) and k = 5 always
# answers 0. Every checksum folds an
# answer as check = (check * 131 +
# ans) % 1000000007, with a negative
# remainder folded back by adding the
# modulus (answers here are never
# negative, so the fold is belt and
# braces).
#


def fold(check, ans):
    v = (check * 131 + ans) % 1000000007
    if v < 0:
        v += 1000000007
    return v


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 5000
    k = rng.next() % 6
    return n, k


def main():
    cases = [
        (4, 1),
        (7, 2),
        (1, 0),
        (1, 1),
        (1, 5),
        (2, 1),
        (3, 2),
        (4, 2),
        (7, 3),
        (7, 1),
        (8, 1),
        (15, 2),
        (15, 3),
        (16, 1),
        (31, 3),
        (31, 4),
        (127, 4),
        (128, 4),
        (255, 4),
        (100, 2),
        (100, 3),
        (1000, 3),
        (1000, 4),
        (100000, 3),
        (100000, 4),
        (0, 1),
        (-5, 1),
        (10, -1),
        (10, 6),
    ]
    print(" ".join(str(popcount_depth(n, k))
                   for n, k in cases))
    big = 0
    for i in range(100):
        n = 3000 + i * 271
        k = i % 6
        big = fold(big, popcount_depth(n, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3621)
    check = 0
    for _case in range(1000):
        n, k = random_case(rng)
        check = fold(check, popcount_depth(n, k))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

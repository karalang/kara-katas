#!/usr/bin/env python3
# LeetCode #3648: Minimum Sensors to Cover
# Grid -- the Python mirror of the star arm.
# An n x m grid, a sensor on cell (r, c)
# covering every cell within Chebyshev
# distance k, that is
# max(|r - r'|, |c - c'|) <= k; return the
# minimum number of sensors covering every
# cell, for 1 <= n, m <= 10^3 and
# 0 <= k <= 10^3.
#
# One sensor covers a (2k + 1) x (2k + 1)
# square (clipped at the edges), so with
# width w = 2k + 1 the answer is
# ceil(n / w) * ceil(m / w): band-start rows
# 0, w, 2w, ... are pairwise more than a
# sensor's reach apart, each such row needs
# its own ceil(m / w) sensors, and one
# sensor at the centre of each band-grid
# cell achieves the product. This mirror is
# that closed form, two ceiling divisions
# and a multiply, with the same harness as
# the Kara star arm; its output is
# byte-identical.
#


def min_sensors(n, m, k):
    width = 2 * k + 1
    return (-(-n // width)
            * -(-m // width))


# ---- test harness
# The first two cases are the examples:
# (n, m, k) = (5, 5, 1) answering 4 and
# (2, 2, 2) answering 1. Then extras in
# order: (1, 1, 0), a single cell with no
# reach; (1, 1, 1000), the same cell at the
# k ceiling; (3, 3, 1), exactly one sensor's
# 3x3 square; (4, 3, 1), one row past it, so
# a second row band; (6, 6, 1), two bands
# each way; (7, 7, 1), one past two bands
# each way, so three; (10, 1, 0) and
# (1, 10, 0), a line with k = 0 needing a
# sensor per cell; (30, 30, 0), the same at
# 900 cells; (1000, 1000, 1000), the whole
# constraint ceiling under one sensor;
# (1000, 999, 499) and (999, 1000, 499),
# width 999 bands splitting only the long
# side; (1000, 1000, 333), width 667, two
# bands each way; (1000, 1, 0) and
# (1, 1000, 0), a full line at k = 0; (17,
# 29, 3), width 7, three row bands by five
# column bands; and (100, 7, 2), width 5,
# twenty by two. Answers are printed
# space-separated on the first line:
# 4 1 1 1 1 2 4 9 10 10 900 1 2 2 4 1000
# 1000 15 40. Then a big case folding the
# 125 constructed cases with x, y and z
# each in 0..4: n = 1 + 23x + 7y, m = 1 +
# 29y + 11z and k = 3z + x, so n reaches
# 121, m reaches 161 and k reaches 16,
# mixing k = 0 corners with wide sensors.
# And 1000 random cases from the LCG (seed
# 3648): each case first draws a kind in
# 0..3 -- kind 0 a small grid (n, m in
# 1..40, k in 0..5), kind 1 a medium grid
# (n, m in 1..200, k in 0..20), kind 2 a
# tall grid (n in 1..1000, m in 1..30, k in
# 0..10) and kind 3 the same transposed --
# so every arm, including the grid-marking
# brute arm, stays feasible (at most 40000
# cells a case) while answers reach 30880
# and 97 of the 1000 cases have k = 0.
# Every checksum folds an answer as
# check = (check * 131 + ans) % 1000000007.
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
    kind = rng.next() % 4
    if kind == 0:
        return (1 + rng.next() % 40,
                1 + rng.next() % 40,
                rng.next() % 6)
    if kind == 1:
        return (1 + rng.next() % 200,
                1 + rng.next() % 200,
                rng.next() % 21)
    if kind == 2:
        return (1 + rng.next() % 1000,
                1 + rng.next() % 30,
                rng.next() % 11)
    return (1 + rng.next() % 30,
            1 + rng.next() % 1000,
            rng.next() % 11)


def constructed_case(x, y, z):
    return (1 + 23 * x + 7 * y,
            1 + 29 * y + 11 * z,
            3 * z + x)


def main():
    cases = [
        (5, 5, 1), (2, 2, 2), (1, 1, 0),
        (1, 1, 1000), (3, 3, 1), (4, 3, 1),
        (6, 6, 1), (7, 7, 1), (10, 1, 0),
        (1, 10, 0), (30, 30, 0),
        (1000, 1000, 1000), (1000, 999, 499),
        (999, 1000, 499), (1000, 1000, 333),
        (1000, 1, 0), (1, 1000, 0),
        (17, 29, 3), (100, 7, 2),
    ]
    shown = []
    for (n, m, k) in cases:
        shown.append(str(min_sensors(n, m, k)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                (n, m, k) = constructed_case(
                    x, y, z)
                big = fold(
                    big, min_sensors(n, m, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3648)
    check = 0
    for _case in range(1000):
        (n, m, k) = random_case(rng)
        check = fold(
            check, min_sensors(n, m, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

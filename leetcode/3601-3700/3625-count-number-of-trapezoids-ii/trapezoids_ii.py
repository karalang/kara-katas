#!/usr/bin/env python3
# LeetCode #3625: Count Number
# of Trapezoids II -- the star
# arm mirrored in Python. A
# trapezoid is a convex
# quadrilateral with at least
# one pair of parallel sides;
# parallelograms count, once.
# Points are distinct, n <= 500,
# coordinates in [-1000, 1000].
# Exact integer arithmetic; no
# floats, and no modulus.
#
# Pairs of segments with the
# same reduced, sign-normalized
# direction on distinct lines
# (line invariant c = dy * x -
# dx * y) count each trapezoid
# once per pair of parallel
# sides, parallelograms twice.
# Subtract the parallelograms:
# segment pairs sharing a
# midpoint, minus the collinear
# such pairs, grouped by
# (midpoint, direction). Keys
# are packed into one int each
# exactly as in the Kara arm.
# A point row that is not
# exactly [x, y], or a repeated
# point, answers 0. Output is
# byte-identical to
# trapezoids_ii.kara.

import math


def choose2(c):
    return c * (c - 1) // 2


def trapezoids_ii(points):
    for p in points:
        if len(p) != 2:
            return 0
    by_dir = {}
    by_line = {}
    by_mid = {}
    by_mid_dir = {}
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            x1, y1 = points[i]
            x2, y2 = points[j]
            dx = x2 - x1
            dy = y2 - y1
            if dx == 0 and dy == 0:
                return 0
            g = math.gcd(dx, dy)
            dx //= g
            dy //= g
            if dx < 0 or (dx == 0 and dy < 0):
                dx = -dx
                dy = -dy
            c = dy * x1 - dx * y1
            dir_key = (dx + 2000) * 4001 \
                + (dy + 2000)
            line_key = dir_key * 8000001 \
                + (c + 4000000)
            mid_key = (x1 + x2 + 2000) * 4001 \
                + (y1 + y2 + 2000)
            mid_dir_key = mid_key * 16008001 \
                + dir_key
            by_dir[dir_key] = \
                by_dir.get(dir_key, 0) + 1
            by_line[line_key] = \
                by_line.get(line_key, 0) + 1
            by_mid[mid_key] = \
                by_mid.get(mid_key, 0) + 1
            by_mid_dir[mid_dir_key] = \
                by_mid_dir.get(mid_dir_key, 0) + 1
    ans = 0
    for c in by_dir.values():
        ans += choose2(c)
    for c in by_line.values():
        ans -= choose2(c)
    for c in by_mid.values():
        ans -= choose2(c)
    for c in by_mid_dir.values():
        ans += choose2(c)
    return ans


# ---- test harness
# ------------------------
# The first two cases are the
# examples in the README:
# [[-3,2],[3,0],[2,3],[3,2],
# [2,-3]] answering 2 and
# [[0,0],[1,0],[0,1],[2,1]]
# answering 1. Then extras: no
# points; three points; four
# collinear; four collinear with
# a shared midpoint (the
# degenerate diagonal pair);
# three collinear plus one; a
# unit square; a slanted
# parallelogram; a
# non-parallelogram trapezoid; a
# quadrilateral with no parallel
# pair; a point inside a
# triangle; a square listed in
# crossing (bow-tie) order; the
# 3x2 and 3x3 grids; four
# collinear points under a
# parallel pair; corners at the
# +/-1000 coordinate ceiling; a
# malformed one-coordinate row
# answering 0; two rows of
# four; the shared-midpoint
# collinear four under a
# parallel pair; a point inside
# a trapezoid; and two stacked
# parallelograms sharing a side.
# Answers are printed
# space-separated on the first
# line: 2 1 0 0 0 0 0 1 1 1 0 0
# 1 9 50 6 1 0 36 6 1 6. Then a
# big case folding the answer
# for every (levels, per level)
# with levels in 1..10 and per
# level in 1..6 (60 grids, point
# (j, i) for j below per level
# and i below levels). And 1000
# random cases from the LCG
# (seed 3625): n uniform in
# 4..12, points drawn without
# replacement from the 5x4 cell
# grid x in -2..2, y in -1..2
# (cell = draw % 20, retrying
# used cells), so parallel
# pairs, parallelograms and
# collinear triples all recur.
# Every checksum folds an answer
# as check = (check * 131 + got)
# % 1000000007, folding a
# negative residue back by
# adding the modulus.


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
    n = 4 + rng.next() % 9
    used = [False] * 20
    points = []
    while len(points) < n:
        cell = rng.next() % 20
        if used[cell]:
            continue
        used[cell] = True
        points.append([cell % 5 - 2,
                       cell // 5 - 1])
    return points


def main():
    cases = [
        [[-3, 2], [3, 0], [2, 3],
            [3, 2], [2, -3]],
        [[0, 0], [1, 0], [0, 1], [2, 1]],
        [],
        [[0, 0], [1, 0], [2, 0]],
        [[0, 0], [1, 0], [2, 0], [3, 0]],
        [[-2, 0], [-1, 0], [1, 0], [2, 0]],
        [[0, 0], [1, 0], [2, 0], [0, 1]],
        [[0, 0], [1, 0], [0, 1], [1, 1]],
        [[0, 0], [3, 0], [1, 2], [4, 2]],
        [[0, 0], [4, 0], [1, 2], [3, 2]],
        [[0, 0], [3, 0], [4, 2], [1, 3]],
        [[0, 0], [6, 0], [0, 6], [2, 1]],
        [[0, 0], [2, 2], [2, 0], [0, 2]],
        [[0, 0], [1, 0], [2, 0],
            [0, 1], [1, 1], [2, 1]],
        [[0, 0], [1, 0], [2, 0],
            [0, 1], [1, 1], [2, 1],
            [0, 2], [1, 2], [2, 2]],
        [[0, 0], [1, 0], [2, 0], [3, 0],
            [0, 1], [1, 1]],
        [[-1000, -1000], [1000, -1000],
            [-1000, 1000], [1000, 1000]],
        [[0, 0], [1, 0], [0, 1], [1]],
        [[0, 0], [1, 0], [2, 0], [3, 0],
            [0, 1], [1, 1], [2, 1], [3, 1]],
        [[-2, 0], [-1, 0], [1, 0], [2, 0],
            [-1, 1], [1, 1]],
        [[0, 0], [5, 0], [2, 3], [3, 3],
            [2, 1]],
        [[0, 0], [2, 0], [3, 1], [1, 1],
            [0, 2], [2, 2]],
    ]
    print(" ".join(str(trapezoids_ii(c))
                   for c in cases))
    big = 0
    for levels in range(1, 11):
        for per in range(1, 7):
            points = [[j, i]
                      for i in range(levels)
                      for j in range(per)]
            big = fold(big, trapezoids_ii(points))
    print(f"big case: checksum {big}")
    rng = Lcg(3625)
    check = 0
    for _case in range(1000):
        points = random_case(rng)
        check = fold(check, trapezoids_ii(points))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

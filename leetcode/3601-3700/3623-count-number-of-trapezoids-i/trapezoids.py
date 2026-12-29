#!/usr/bin/env python3
# LeetCode #3623: Count Number
# of Trapezoids I -- the star arm
# mirrored in Python. A
# horizontal trapezoid's four
# points split into two pairs on
# two distinct horizontal lines;
# return how many such choices
# of four distinct points there
# are, modulo 10^9 + 7.
#
# Count the points on each y
# level in a dict; a level with c
# points offers C(c, 2) =
# c * (c - 1) / 2 horizontal
# sides, and walking the levels
# with `prev`, the total sides
# on levels already seen, adds
# pairs * prev per level, modulo
# 10^9 + 7. A point row that is
# not exactly [x, y] answers 0.
# Output is byte-identical to
# trapezoids.kara.


def trapezoids(points):
    counts = {}
    for p in points:
        if len(p) != 2:
            return 0
        counts[p[1]] = counts.get(p[1], 0) + 1
    ans = 0
    prev = 0
    for c in counts.values():
        pairs = (c * (c - 1) // 2) % 1000000007
        ans = (ans + pairs * prev) % 1000000007
        prev = (prev + pairs) % 1000000007
    return ans


# ---- test harness
# ------------------------
# The first two cases are the
# examples in the README:
# [[1,0],[2,0],[3,0],[2,2],[3,2]]
# answering 3 (three sides on
# y = 0, one on y = 2) and
# [[0,0],[1,0],[0,1],[2,1]]
# answering 1. Then extras: no
# points; three points; four on
# one level; four on distinct
# levels; a 2+1+1 split (one
# horizontal side, not a pair);
# a 3+1 split; a unit square;
# 3+3, 4+2, 2+2+2 and 3+2+2
# level splits; corners at the
# +/-10^8 coordinate ceiling; a
# parallelogram with horizontal
# top and bottom; a malformed
# one-coordinate row answering 0;
# 5+5 (10 sides each way, 100);
# one pair among singletons; and
# a 3+2 split at negative and
# positive levels. Answers are
# printed space-separated on the
# first line: 3 1 0 0 0 0 0 0 1 9
# 6 3 7 1 1 0 100 0 3. Then a big
# case folding the answer for
# every (levels, per level) with
# levels in 1..10 and per level
# in 1..6 (60 grids, point (j, i)
# for j below per level and i
# below levels). And 1000 random
# cases from the LCG (seed 3623):
# n uniform in 4..12, points
# drawn without replacement from
# the 5x4 cell grid x in -2..2,
# y in -1..2 (cell = draw % 20,
# retrying used cells), so level
# collisions and trapezoids both
# recur. Every checksum folds an
# answer as check = (check * 131
# + got) % 1000000007, folding a
# negative residue back by adding
# the modulus.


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
        [[1, 0], [2, 0], [3, 0],
            [2, 2], [3, 2]],
        [[0, 0], [1, 0], [0, 1], [2, 1]],
        [],
        [[0, 0], [1, 0], [2, 0]],
        [[0, 0], [1, 0], [2, 0], [3, 0]],
        [[0, 0], [0, 1], [0, 2], [0, 3]],
        [[0, 0], [2, 0], [1, 1], [3, 2]],
        [[0, 0], [1, 0], [2, 0], [0, 1]],
        [[0, 0], [1, 0], [0, 1], [1, 1]],
        [[0, 0], [1, 0], [2, 0],
            [0, 1], [1, 1], [2, 1]],
        [[0, 0], [1, 0], [2, 0], [3, 0],
            [0, 1], [1, 1]],
        [[0, 0], [1, 0], [0, 1], [1, 1],
            [0, 2], [1, 2]],
        [[0, 0], [1, 0], [2, 0],
            [0, 1], [1, 1], [0, 2], [1, 2]],
        [[-100000000, -100000000],
            [100000000, -100000000],
            [-100000000, 100000000],
            [100000000, 100000000]],
        [[0, 0], [3, 0], [1, 2], [4, 2]],
        [[0, 0], [1, 0], [0, 1], [1]],
        [[0, 0], [1, 0], [2, 0], [3, 0],
            [4, 0], [0, 1], [1, 1], [2, 1],
            [3, 1], [4, 1]],
        [[0, 0], [1, 0], [0, 1],
            [0, 2], [0, 3]],
        [[-5, -7], [-1, -7], [2, 9],
            [6, 9], [6, -7]],
    ]
    print(" ".join(str(trapezoids(c))
                   for c in cases))
    big = 0
    for levels in range(1, 11):
        for per in range(1, 7):
            points = [[j, i]
                      for i in range(levels)
                      for j in range(per)]
            big = fold(big, trapezoids(points))
    print(f"big case: checksum {big}")
    rng = Lcg(3623)
    check = 0
    for _case in range(1000):
        points = random_case(rng)
        check = fold(check, trapezoids(points))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

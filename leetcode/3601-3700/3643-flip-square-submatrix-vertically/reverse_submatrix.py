#!/usr/bin/env python3
# LeetCode #3643: Flip Square Submatrix
# Vertically -- the star arm mirrored in
# Python. Given an m x n grid and the top-left
# corner (x, y) of a k x k submatrix, flip
# that submatrix vertically -- reverse the
# order of its rows -- and return the whole
# grid.
#
# Two row pointers walk toward each other
# inside the square, swapping the two rows'
# segments in columns y..y + k cell by cell
# on a copy of the grid, then stepping
# inward. The input is never mutated. Output
# is byte-identical to reverse_submatrix.kara.
#


def reverse_submatrix(grid, x, y, k):
    out = [row[:] for row in grid]
    top = x
    bottom = x + k - 1
    while top < bottom:
        for j in range(y, y + k):
            tmp = out[top][j]
            out[top][j] = out[bottom][j]
            out[bottom][j] = tmp
        top += 1
        bottom -= 1
    return out


# ---- test harness
# The first two cases are the examples in the
# README. Then extras: a k = 1 submatrix in
# the middle of a 3x3 (identity); a 1x1 grid;
# a full even flip of a 2x2; a full odd flip
# of a 3x3 (middle row fixed); a k = 2 square
# in the bottom-right corner of a 3x4; a k = 2
# square against the top edge, offset one
# column; the value extremes 100 and 1 in a
# tall 3x2; a single row and a single column
# (k = 1 is all that fits); a 3x3 whose top
# and bottom rows already match (the flip
# changes nothing); a k = 3 square with a
# one-cell margin on every side of a 5x5; a
# k = 2 square against the bottom-left corner
# of a 4x3; an all-equal 2x2; and a k = 2
# square in the top-right corner of a wide
# 2x5. Every output grid is flattened
# row-major and all of them are printed
# space-separated on the first line:
# 1 2 3 4 13 14 15 8 9 10 11 12 5 6 7 16 3 4 4 2 2 3 2 3 1 2 3 4 5 6 7 8 9 42 3 4 1 2 7 8 9 4 5 6 1 2 3 1 2 3 4 5 6 11 12 9 10 7 8 1 5 6 4 2 3 7 8 9 1 100 100 1 50 50 5 6 7 5 6 7 1 2 3 4 5 6 1 2 3 1 2 3 4 5 6 17 18 19 10 11 12 13 14 15 16 7 8 9 20 21 22 23 24 25 1 2 3 4 5 6 10 11 9 7 8 12 7 7 7 7 1 2 3 9 10 6 7 8 4 5.
# Then a big case folding the 125 constructed
# cases with a, b and c each in 0..4: a 4x5
# grid with cell (i, j) = 1 + (a*i + b*j +
# c*(i + j)) % 9, flipped at x = a % 2,
# y = b % 3 with k = 1 + c % 3. And 1000
# random cases from the LCG (seed 3643): each
# case first draws a kind; kind 0 draws m and
# n uniform in 1..6 and values uniform in
# 1..3 (many duplicates), while kind 1 draws
# m and n uniform in 1..8 and values uniform
# in 1..100; then x uniform in 0..m-1, y
# uniform in 0..n-1 and k uniform in
# 1..min(m - x, n - y). Every checksum folds
# every output cell in row-major order as
# check = (check * 131 + ans) % 1000000007.
#


def fold(check, got):
    return (check * 131 + got) % 1000000007


def fold_grid(check, grid):
    for row in grid:
        for v in row:
            check = fold(check, v)
    return check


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
        m = 1 + rng.next() % 6
        n = 1 + rng.next() % 6
        spread = 3
    else:
        m = 1 + rng.next() % 8
        n = 1 + rng.next() % 8
        spread = 100
    grid = [[1 + rng.next() % spread
             for _j in range(n)]
            for _i in range(m)]
    x = rng.next() % m
    y = rng.next() % n
    limit = min(m - x, n - y)
    k = 1 + rng.next() % limit
    return grid, x, y, k


def constructed_case(a, b, c):
    return [[1 + (a * i + b * j + c * (i + j)) % 9
             for j in range(5)]
            for i in range(4)]


def main():
    cases = [
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 1, 0, 3),
        ([[3, 4, 2, 3], [2, 3, 4, 2]], 0, 2, 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1, 1),
        ([[42]], 0, 0, 1),
        ([[1, 2], [3, 4]], 0, 0, 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 0, 3),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], 1, 2, 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 1, 2),
        ([[100, 1], [1, 100], [50, 50]], 0, 0, 2),
        ([[5, 6, 7]], 0, 1, 1),
        ([[5], [6], [7]], 0, 0, 1),
        ([[1, 2, 3], [4, 5, 6], [1, 2, 3]], 0, 0, 3),
        ([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20], [21, 22, 23, 24, 25]], 1, 1, 3),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]], 2, 0, 2),
        ([[7, 7], [7, 7]], 0, 0, 2),
        ([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], 0, 3, 2),
    ]
    shown = []
    for grid, x, y, k in cases:
        out = reverse_submatrix(grid, x, y, k)
        for row in out:
            for v in row:
                shown.append(str(v))
    print(" ".join(shown))
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                grid = constructed_case(a, b, c)
                out = reverse_submatrix(
                    grid, a % 2, b % 3, 1 + c % 3)
                big = fold_grid(big, out)
    print(f"big case: checksum {big}")
    rng = Lcg(3643)
    check = 0
    for _case in range(1000):
        grid, x, y, k = random_case(rng)
        out = reverse_submatrix(grid, x, y, k)
        check = fold_grid(check, out)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

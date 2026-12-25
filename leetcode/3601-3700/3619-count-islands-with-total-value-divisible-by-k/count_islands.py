#!/usr/bin/env python3
# LeetCode #3619: Count Islands
# With Total Value Divisible by K
# -- the star arm mirrored in
# Python. An island is a group of
# positive cells connected
# 4-directionally; return how many
# islands have a total value
# divisible by k.
#
# Scan once; the first unvisited
# land cell starts an
# explicit-stack flood fill,
# marking cells seen when pushed,
# keeping the running total modulo
# k, and counting the island when
# the stack empties on a total of
# 0 mod k. Degenerate inputs
# answer 0 and nonpositive cells
# are water. Output is
# byte-identical to
# count_islands.kara.


def star_shape_ok(grid, k):
    if k < 1 or len(grid) == 0:
        return False
    n = len(grid[0])
    if n == 0:
        return False
    for i in range(len(grid)):
        if len(grid[i]) != n:
            return False
    return True


def count_islands(grid, k):
    if not star_shape_ok(grid, k):
        return 0
    m = len(grid)
    n = len(grid[0])
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    seen = [False] * (m * n)
    ans = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] <= 0 or seen[i * n + j]:
                continue
            sum_mod = 0
            stack = [i * n + j]
            seen[i * n + j] = True
            while stack:
                cur = stack.pop()
                x = cur // n
                y = cur % n
                sum_mod = (sum_mod
                           + grid[x][y] % k) % k
                for d in dirs:
                    a = x + d[0]
                    b = y + d[1]
                    if (0 <= a < m and 0 <= b < n
                            and grid[a][b] > 0
                            and not seen[a * n + b]):
                        seen[a * n + b] = True
                        stack.append(a * n + b)
            if sum_mod == 0:
                ans += 1
    return ans


# ---- test harness
# ------------------------
# The first two cases are the
# examples in the README: the
# 5x5 grid at k = 5 answering 2
# (island sums 8, 5, 15, 8), and
# the 3x3 checkerboard of 3s at
# k = 3 answering 6 (six
# diagonally-touching singletons,
# diagonals do not connect).
# Then extras: a single water
# cell; a single land cell
# divisible and not; all water;
# two diagonal cells at k = 1
# (two islands) and k = 2 (none
# divisible); one 2x2 island
# summing to 10 at k = 5 and
# k = 3; a single row 2, 3, 5
# separated by water at k = 5
# and k = 1; a single column;
# a ring around a hole summing
# to 8 at k = 4 and k = 3; a 3x3
# checkerboard of 2s (five
# islands, all divisible by 2);
# cells at the 10^6 ceiling
# joined and separated, at
# k = 10^6 and at k = 999983;
# two rows of islands split by
# a water row; a mixed 3x4; and
# the degenerate inputs -- no
# rows, an empty row, a ragged
# grid, k = 0, and a negative
# cell treated as water -- all
# answering 0 except the last,
# whose lone 5 is divisible by
# 5. Answers are printed
# space-separated on the first
# line: 2 6 0 1 0 0 2 0 1 0 1 3
# 1 1 0 5 1 2 0 3 2 0 0 0 0 1.
# Then a big case folding the
# answer for every (m, n) with m
# and n in 1..10 (100 grids,
# cell (i, j) is (i * 13 + j * 29
# + m * 3 + n * 5) % 7, so zeros
# split islands, and k is
# 1 + (m + n) % 5). And 1000
# random cases from the LCG
# (seed 3619): m and n uniform
# in 1..6, each cell 0 with
# probability 1/3 and otherwise
# uniform in 1..8, k uniform in
# 1..7, so divisible and
# indivisible islands both
# recur. Every checksum folds an
# answer as check = (check * 131
# + ans + 1) % 1000000007, the
# +1 keeping a 0 answer visible
# in the fold.


def fold(check, ans):
    return (check * 131 + ans + 1) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    m = 1 + rng.next() % 6
    n = 1 + rng.next() % 6
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            v = rng.next() % 12
            if v < 4:
                row.append(0)
            else:
                row.append(v - 3)
        grid.append(row)
    k = 1 + rng.next() % 7
    return grid, k


def main():
    cases = [
        ([[0, 2, 1, 0, 0], [0, 5, 0, 0, 5],
            [0, 0, 1, 0, 0], [0, 1, 4, 7, 0],
            [0, 2, 0, 0, 8]], 5),
        ([[3, 0, 3, 0], [0, 3, 0, 3],
            [3, 0, 3, 0]], 3),
        ([[0]], 1),
        ([[5]], 5),
        ([[5]], 3),
        ([[0, 0], [0, 0]], 4),
        ([[1, 0], [0, 1]], 1),
        ([[1, 0], [0, 1]], 2),
        ([[1, 2], [3, 4]], 5),
        ([[1, 2], [3, 4]], 3),
        ([[2, 0, 3, 0, 5]], 5),
        ([[2, 0, 3, 0, 5]], 1),
        ([[2], [0], [3]], 3),
        ([[1, 1, 1], [1, 0, 1],
            [1, 1, 1]], 4),
        ([[1, 1, 1], [1, 0, 1],
            [1, 1, 1]], 3),
        ([[2, 0, 2], [0, 2, 0],
            [2, 0, 2]], 2),
        ([[1000000, 1000000]], 1000000),
        ([[1000000, 0, 1000000]], 1000000),
        ([[1000000, 0, 1000000]], 999983),
        ([[4, 0, 6], [0, 0, 0],
            [9, 0, 10]], 2),
        ([[1, 1, 0, 2], [0, 1, 0, 2],
            [3, 0, 0, 0]], 3),
        ([], 3),
        ([[]], 3),
        ([[1, 2], [3]], 1),
        ([[5]], 0),
        ([[-5, 5]], 5),
    ]
    print(" ".join(str(count_islands(g, k))
                   for g, k in cases))
    big = 0
    for m in range(1, 11):
        for n in range(1, 11):
            grid = [[(i * 13 + j * 29
                      + m * 3 + n * 5) % 7
                     for j in range(n)]
                    for i in range(m)]
            k = 1 + (m + n) % 5
            big = fold(big, count_islands(grid, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3619)
    check = 0
    for _case in range(1000):
        grid, k = random_case(rng)
        check = fold(check,
                     count_islands(grid, k))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

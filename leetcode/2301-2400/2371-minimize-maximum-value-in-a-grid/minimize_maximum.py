#!/usr/bin/env python3
# LeetCode #2371: Minimize Maximum Value in a Grid --
# Python mirror of the star arm: sort the cells by their original
# value and hand out ranks smallest first; a cell's rank is one
# more than the largest rank already handed out in its row or
# column, which is the smallest rank keeping it above every
# originally smaller cell sharing that row or column.


def minimize_maximum(grid):
    m = len(grid)
    if m == 0:
        return []
    n = len(grid[0])
    cells = sorted((grid[r][c], r, c) for r in range(m) for c in range(n))
    row_max = [0] * m
    col_max = [0] * n
    ans = [[0] * n for _ in range(m)]
    for value, r, c in cells:
        rank = max(row_max[r], col_max[c]) + 1
        ans[r][c] = rank
        row_max[r] = rank
        col_max[c] = rank
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(grid):
    if not grid:
        return "empty"
    return ";".join(",".join(str(v) for v in row) for row in grid)


def fold(grid, check, total):
    for row in grid:
        for got in row:
            total += got
            check = (check * 131 + got) % 1000000007
    return check, total


# the grid holding 1..m*n in the permutation numbered `code` in
# factorial (Lehmer-code) order, filled row by row
def perm_grid(code, m, n):
    k = m * n
    pool = list(range(1, k + 1))
    vals = []
    rest = code
    for size in range(k, 0, -1):
        fact = 1
        for i in range(2, size):
            fact *= i
        idx = rest // fact
        rest %= fact
        vals.append(pool.pop(idx))
    return [[vals[r * n + c] for c in range(n)] for r in range(m)]


# a random grid of distinct values: 1..m*n shuffled by Fisher-Yates
def random_grid(seed, m, n):
    k = m * n
    vals = list(range(1, k + 1))
    for i in range(k - 1, 0, -1):
        seed, r = next_random(seed)
        j = r % (i + 1)
        vals[i], vals[j] = vals[j], vals[i]
    return seed, [[vals[r * n + c] for c in range(n)] for r in range(m)]


def main():
    shown = [
        minimize_maximum([[3, 1], [2, 5]]),
        minimize_maximum([[10]]),
        minimize_maximum([[1, 2, 3]]),
        minimize_maximum([[3, 2, 1]]),
        minimize_maximum([[1], [2], [3]]),
        minimize_maximum([[2, 1], [4, 3]]),
        minimize_maximum([[5, 4], [3, 2]]),
        minimize_maximum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        minimize_maximum([[9, 8, 7], [6, 5, 4], [3, 2, 1]]),
        minimize_maximum([[1, 2, 6], [4, 3, 5]]),
        minimize_maximum([]),
    ]
    print(" ".join(show(g) for g in shown))
    # the big line: every permutation of 1..m*n for the shapes
    # 1x5, 5x1, 2x2, 2x3 and 3x2 -- 1704 grids
    check = 0
    total = 0
    for m, n in [(1, 5), (5, 1), (2, 2), (2, 3), (3, 2)]:
        combos = 1
        for i in range(2, m * n + 1):
            combos *= i
        for code in range(combos):
            check, total = fold(minimize_maximum(perm_grid(code, m, n)), check, total)
    print(f"big sweep: 1704 combos, {total} rank in all, checksum {check}")
    seed = 2371
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 4
        seed, r = next_random(seed)
        n = 1 + r % 4
        seed, grid = random_grid(seed, m, n)
        check, total = fold(minimize_maximum(grid), check, total)
    print(f"2000 random cases: {total} rank in all, checksum {check}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# LeetCode #3446: Sort Matrix by Diagonals --
# Python mirror of the star arm: group cells by
# diagonal d = i - j, sort each diagonal (d >= 0,
# the bottom-left triangle including the main
# diagonal, non-increasing; d < 0, the top-right
# triangle, non-decreasing), write it back.

def sort_matrix_by_diagonals(grid):
    n = len(grid)
    if any(len(row) != n for row in grid):
        # outside the constraints: not square
        return [row[:] for row in grid]
    out = [row[:] for row in grid]
    for d in range(1 - n, n):
        cells = [(i, i - d) for i in range(n) if 0 <= i - d < n]
        vals = sorted((out[i][j] for i, j in cells), reverse=d >= 0)
        for (i, j), v in zip(cells, vals):
            out[i][j] = v
    return out


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def fold_grid(check, grid):
    for row in grid:
        for cell in row:
            check = fold_check(check, cell + 100000)
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = sort_matrix_by_diagonals
    shown = [
        f([[1, 7, 3], [9, 8, 2], [4, 5, 6]]),
        f([[0, 1], [1, 2]]),
        f([[1]]),
        f([[-1, -5], [3, -2]]),
        f([[9, 1, 2], [8, 5, 3], [7, 6, 1]]),
        f([[1, 9, 8], [2, 3, 7], [4, 5, 6]]),
        f([[2, 2, 1], [2, 2, 2], [1, 2, 2]]),
        f([[5, 4, 3], [2, 1, 0], [-1, -2, -3]]),
        f([[3, -2, 7, 0], [9, 4, -5, 6], [1, 8, 2, -3], [0, -7, 5, 4]]),
        f([[-100000, 100000], [100000, -100000]]),
        f([]),
        f([[1, 2, 3], [4, 5]]),
    ]
    print(" | ".join(str(g) for g in shown))
    # the big case: the constraint maximum 10x10,
    # grid[i][j] = (i * 37 + j * 91 + 13) % 200001
    # - 100000, spanning the full value range.
    big = [
        [(i * 37 + j * 91 + 13) % 200001 - 100000 for j in range(10)]
        for i in range(10)
    ]
    print(f"big case: 10x10, checksum {fold_grid(0, f(big))}")
    # 2000 random cases: n = 1..10, values -20..20.
    # Each output cell folds in as cell + 100000,
    # row-major.
    seed = 3446
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        grid = []
        for _i in range(n):
            row = []
            for _j in range(n):
                seed, r = next_random(seed)
                row.append(r % 41 - 20)
            grid.append(row)
        check = fold_grid(check, f(grid))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

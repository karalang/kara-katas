#!/usr/bin/env python3
# LeetCode #3446 bench -- Python: the star arm
# (group cells by diagonal d = i - j, sort each
# diagonal -- non-increasing for d >= 0,
# non-decreasing for d < 0 -- write it back) on
# 25 random 160x160 matrices from the LCG,
# values -10000..10000. The checksum folds in
# every output cell + 100000, row-major.
# Generation is inside the timed region.

def sort_matrix(grid):
    n = len(grid)
    out = [row[:] for row in grid]
    for d in range(1 - n, n):
        cells = [(i, i - d) for i in range(n) if 0 <= i - d < n]
        vals = sorted((out[i][j] for i, j in cells), reverse=d >= 0)
        for (i, j), v in zip(cells, vals):
            out[i][j] = v
    return out


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3446
    check = 0
    for _case in range(25):
        grid = []
        for _i in range(160):
            row = []
            for _j in range(160):
                seed, r = next_random(seed)
                row.append(r % 20001 - 10000)
            grid.append(row)
        out = sort_matrix(grid)
        for row in out:
            for cell in row:
                check = (check * 131 + cell + 100000) % 1000000007
    print(f"25 queries: checksum {check}")


if __name__ == "__main__":
    main()

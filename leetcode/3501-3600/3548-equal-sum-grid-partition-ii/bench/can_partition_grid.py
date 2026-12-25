#!/usr/bin/env python3
# LeetCode #3548 bench -- Python: the
# star arm (prefix sums swept in both
# cut directions, a value-frequency
# dict for each side of the cut, and
# the rectangle characterization of
# removable cells) on 200 grids of
# 60x60 cells, values 1..100000 drawn
# row by row from the LCG (seed 3548).
# Generation is inside the timed
# region. The checksum folds in every
# answer bit (1 for true, 0 for
# false) as check = (check * 131 +
# bit + 1) % 1000000007.


def bump_freq(freq, value, delta):
    freq[value] = freq.get(value, 0) + delta


def removable(grid, r0, r1, c0, c1, freq,
              diff):
    rows = r1 - r0
    cols = c1 - c0
    if rows >= 2 and cols >= 2:
        return freq.get(diff, 0) > 0
    if rows == 1 and cols >= 2:
        return (grid[r0][c0] == diff
                or grid[r0][c1 - 1] == diff)
    if cols == 1 and rows >= 2:
        return (grid[r0][c0] == diff
                or grid[r1 - 1][c0] == diff)
    return False


def can_partition_grid(grid):
    m = len(grid)
    if m == 0:
        return False
    n = len(grid[0])
    total = sum(sum(row) for row in grid)
    top_freq = {}
    bottom_freq = {}
    for row in grid:
        for x in row:
            bump_freq(bottom_freq, x, 1)
    top_sum = 0
    for k in range(1, m):
        for j in range(n):
            v = grid[k - 1][j]
            bump_freq(top_freq, v, 1)
            bump_freq(bottom_freq, v, -1)
            top_sum += v
        bottom_sum = total - top_sum
        if top_sum == bottom_sum:
            return True
        if (top_sum > bottom_sum
                and removable(
                    grid, 0, k, 0, n, top_freq,
                    top_sum - bottom_sum)):
            return True
        if (bottom_sum > top_sum
                and removable(
                    grid, k, m, 0, n,
                    bottom_freq,
                    bottom_sum - top_sum)):
            return True
    left_freq = {}
    right_freq = {}
    for row in grid:
        for x in row:
            bump_freq(right_freq, x, 1)
    left_sum = 0
    for k in range(1, n):
        for i in range(m):
            v = grid[i][k - 1]
            bump_freq(left_freq, v, 1)
            bump_freq(right_freq, v, -1)
            left_sum += v
        right_sum = total - left_sum
        if left_sum == right_sum:
            return True
        if (left_sum > right_sum
                and removable(
                    grid, 0, m, 0, k, left_freq,
                    left_sum - right_sum)):
            return True
        if (right_sum > left_sum
                and removable(
                    grid, 0, m, k, n,
                    right_freq,
                    right_sum - left_sum)):
            return True
    return False


def next_random(seed):
    seed = (seed * 1103515245
            + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3548
    check = 0
    for _case in range(200):
        grid = []
        for _i in range(60):
            row = []
            for _j in range(60):
                seed, draw = next_random(seed)
                row.append(1 + draw % 100000)
            grid.append(row)
        bit = (1 if can_partition_grid(grid)
               else 0)
        check = (check * 131 + bit + 1) \
            % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()

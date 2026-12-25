#!/usr/bin/env python3
# LeetCode #3548: Equal Sum Grid
# Partition II -- Python mirror of the
# star arm: prefix sums swept in both
# cut directions, with a
# value-frequency dict for each side of
# the cut. A cut already equal succeeds;
# otherwise only the larger side can be
# discounted, by exactly the difference,
# and a cell of that value is removable
# when the section has at least two rows
# and two columns (any removal stays
# connected, so the dict decides), or
# when it is an end cell of a one-row or
# one-column strip of length at least
# two. A single cell can lose nothing.
# Output is byte-identical to the Kara
# arms.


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


def fold_check(check, got):
    bit = 1 if got else 0
    return (check * 131 + bit + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    m = 1 + draw % 5
    seed, draw = next_random(seed)
    n = 1 + draw % 5
    if m == 1 and n == 1:
        n = 2
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            seed, draw = next_random(seed)
            row.append(1 + draw % 6)
        grid.append(row)
    return seed, grid


def sweep_grid(m, n, v):
    return [[1 + (i * 3 + j * 5 + v * 7 + i * j) % 6
             for j in range(n)]
            for i in range(m)]


def main():
    cases = [
        [[1, 4], [2, 3]],
        [[1, 2], [3, 4]],
        [[1, 2, 4], [2, 3, 5]],
        [[4, 1, 8], [3, 2, 6]],
        [[2, 2]],
        [[1, 3]],
        [[3, 1, 2]],
        [[2, 1, 3]],
        [[1, 2, 3]],
        [[3, 1, 1]],
        [[1, 3, 1]],
        [[2, 3, 1]],
        [[1], [3]],
        [[3], [1], [1]],
        [[1, 2], [3, 5]],
        [[2, 2], [2, 2]],
        [[1, 1], [1, 2]],
        [[1, 4, 1, 2]],
        [[1, 1, 1], [1, 6, 1], [1, 1, 1],
         [3, 3, 2]],
        [[10, 1], [1, 1]],
        [[1, 2, 3], [3, 2, 1]],
        [[5, 5]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[2], [2]],
    ]
    shown = [1 if can_partition_grid(g) else 0
             for g in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for m in range(1, 6):
        for n in range(1, 6):
            if m == 1 and n == 1:
                continue
            for v in range(16):
                big = fold_check(
                    big,
                    can_partition_grid(
                        sweep_grid(m, n, v)))
    print(f"big case: checksum {big}")
    seed = 3548
    check = 0
    for _case in range(1000):
        seed, grid = random_case(seed)
        check = fold_check(
            check, can_partition_grid(grid))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

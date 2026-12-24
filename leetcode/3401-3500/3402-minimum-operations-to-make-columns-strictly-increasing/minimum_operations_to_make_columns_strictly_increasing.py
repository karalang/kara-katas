#!/usr/bin/env python3
# LeetCode #3402: Minimum Operations to Make Columns
# Strictly Increasing -- Python mirror of the star arm:
# scan each column top to bottom carrying the previous
# (already fixed) value; a cell keeps its value when it
# already exceeds the cell above, otherwise it rises to
# exactly one more than above and the difference is the
# operations spent on it. The carried value starts at
# -1, below every non-negative cell.


def minimum_operations(grid):
    if not grid:
        return 0
    ops = 0
    for j in range(len(grid[0])):
        prev = -1
        for row in grid:
            v = row[j]
            cur = v if v > prev else prev + 1
            ops += cur - v
            prev = cur
    return ops


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_grid(seed, m, n, vmax):
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            seed, r = next_random(seed)
            row.append(r % vmax)
        grid.append(row)
    return seed, grid


def main():
    shown = [
        minimum_operations([[3, 2], [1, 3], [3, 4], [0, 1]]),
        minimum_operations([[3, 2, 1], [2, 1, 0], [1, 2, 3]]),
        minimum_operations([]),
        minimum_operations([[]]),
        minimum_operations([[0]]),
        minimum_operations([[5]]),
        minimum_operations([[0, 0]]),
        minimum_operations([[0], [0], [0]]),
        minimum_operations([[2], [2], [2]]),
        minimum_operations([[3], [2], [1]]),
        minimum_operations([[0, 5], [0, 5]]),
        minimum_operations([[0, 1], [1, 2], [2, 3]]),
        minimum_operations([[5, 0], [0, 5], [0, 0]]),
        minimum_operations([[2499], [2499]]),
        minimum_operations([[0, 0, 0], [0, 0, 0]]),
        minimum_operations([[3], [2], [1], [0]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: a 50 x 50 grid with grid[i][j] = 49 - i;
    # each column ends as 49..98, row i costs 2i, so the
    # answer is 50 * 2450 = 122500.
    big = [[49 - i for _j in range(50)] for i in range(50)]
    print(f"big case: {minimum_operations(big)}")
    # 2000 random cases: m and n in 1..12, values in
    # 0..vmax for vmax in 1..20, from the same LCG stream.
    seed = 3402
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 12
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        vmax = 1 + r % 20
        seed, grid = random_grid(seed, m, n, vmax)
        check = fold_check(check, minimum_operations(grid))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

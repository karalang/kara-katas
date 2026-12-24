#!/usr/bin/env python3
# LeetCode #3402 bench -- Python: the star arm (scan each
# column carrying the previous fixed value) on 4000
# random 50 x 50 grids from the LCG, values in 0..2500.
# The checksum folds in each answer. Generation is inside
# the timed region for every implementation.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3402
    check = 0
    for _ in range(4000):
        grid = []
        for _i in range(50):
            row = []
            for _j in range(50):
                seed, r = next_random(seed)
                row.append(r % 2500)
            grid.append(row)
        check = (check * 131 + minimum_operations(grid)) % 1000000007
    print(f"4000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

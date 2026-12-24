#!/usr/bin/env python3
# LeetCode #2387 bench -- Python: the star arm (binary search the
# value, per-row upper-bound counts via bisect_right) queried 200
# times on one 499x499 row-sorted grid built from the LCG: each
# row starts at a value under 1000 and steps up by under 2000 per
# column.

from bisect import bisect_right


def matrix_median(grid):
    m = len(grid)
    if m == 0 or len(grid[0]) == 0:
        return 0
    n = len(grid[0])
    k = (m * n + 1) // 2
    lo = min(grid[i][0] for i in range(m))
    hi = max(grid[i][n - 1] for i in range(m))
    while lo < hi:
        mid = lo + (hi - lo) // 2
        count = sum(bisect_right(grid[i], mid) for i in range(m))
        if count >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2387
    grid = []
    for _ in range(499):
        row = []
        seed, r = next_random(seed)
        value = r % 1000
        for j in range(499):
            if j > 0:
                seed, r = next_random(seed)
                value += r % 2000
            row.append(value)
        grid.append(row)
    check = 0
    for _ in range(200):
        got = matrix_median(grid)
        check = (check * 131 + got) % 1000000007
    print(f"200 queries on a 499x499 grid: checksum {check}")


if __name__ == "__main__":
    main()

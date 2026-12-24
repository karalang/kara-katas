#!/usr/bin/env python3
# LeetCode #2387: Median of a Row Wise Sorted Matrix --
# Python mirror of the star arm: binary search the value for the
# smallest x with at least k = (m * n + 1) / 2 elements <= x,
# counting each sorted row with bisect_right (its upper bound).
# The search is bracketed by the smallest first-column element
# and the largest last-column element.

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


def random_case(seed):
    seed, r = next_random(seed)
    m = 1 + 2 * (r % 5)
    seed, r = next_random(seed)
    n = 1 + 2 * (r % 5)
    grid = []
    for _ in range(m):
        row = []
        for _ in range(n):
            seed, r = next_random(seed)
            row.append(1 + r % 20)
        row.sort()
        grid.append(row)
    return seed, grid


def main():
    shown = [
        matrix_median([[1, 1, 2], [2, 3, 3], [1, 3, 4]]),
        matrix_median([[1, 1, 3, 3, 4]]),
        matrix_median([[1]]),
        matrix_median([[1000000]]),
        matrix_median([[3], [4], [8]]),
        matrix_median([[1, 3, 5], [2, 6, 9], [3, 6, 9]]),
        matrix_median([[7, 7, 7], [7, 7, 7], [7, 7, 7]]),
        matrix_median([[1, 1, 1], [1, 1, 1000000], [1000000, 1000000, 1000000]]),
        matrix_median([[1, 1, 1000000], [1000000, 1000000, 1000000], [1000000, 1000000, 1000000]]),
        matrix_median([[-5, -1, 0], [0, 2, 2], [3, 3, 10]]),
        matrix_median([[1, 2, 3, 4, 5]]),
        matrix_median([[5], [4], [3], [2], [1]]),
        matrix_median([[1, 1, 3], [3, 3, 3], [3, 4, 4]]),
        matrix_median([[2, 4, 9], [3, 6, 7], [4, 7, 10]]),
        matrix_median([]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every 3x3 matrix whose rows are non-decreasing
    # triples over {1, 2, 3} -- 10 possible rows, 1000 matrices
    rows = [[a, b, c] for a in range(1, 4) for b in range(a, 4)
            for c in range(b, 4)]
    check = 0
    total = 0
    for i in range(10):
        for j in range(10):
            for l in range(10):
                got = matrix_median([rows[i], rows[j], rows[l]])
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 1000 combos, {total} median in all, checksum {check}")
    seed = 2387
    check = 0
    total = 0
    for _ in range(2000):
        seed, grid = random_case(seed)
        got = matrix_median(grid)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} median in all, checksum {check}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# LeetCode #3459 bench -- Python: the star arm (iterative
# DP over cell, direction, turned and phase, directions
# listed clockwise so the turn from d is (d + 1) % 4) on
# 80 random 120x120 grids from the LCG: each cell is 1
# with probability 1/5 and 2 or 0 with probability 2/5
# each, so alternating 2, 0 runs actually occur. The
# checksum folds in each answer.

DR = [1, 1, -1, -1]
DC = [1, -1, -1, 1]


def len_of_v_diagonal(grid):
    if not grid or not grid[0]:
        return 0
    n = len(grid)
    m = len(grid[0])
    cells = n * m
    dp = [0] * (16 * cells)
    for turned in range(2):
        t = 1 - turned
        for dir in range(4):
            cw = (dir + 1) % 4
            rows = range(n - 1, -1, -1) if DR[dir] > 0 else range(n)
            cols = range(m - 1, -1, -1) if DC[dir] > 0 else range(m)
            for r in rows:
                for c in cols:
                    for phase in range(2):
                        expected = 2 if phase == 0 else 0
                        if grid[r][c] == expected:
                            best = 0
                            nr, nc = r + DR[dir], c + DC[dir]
                            if 0 <= nr < n and 0 <= nc < m:
                                v = dp[((t * 4 + dir) * 2 + (1 - phase)) * cells
                                       + nr * m + nc]
                                if v > best:
                                    best = v
                            if t == 0:
                                tr, tc = r + DR[cw], c + DC[cw]
                                if 0 <= tr < n and 0 <= tc < m:
                                    v = dp[((1 * 4 + cw) * 2 + (1 - phase)) * cells
                                           + tr * m + tc]
                                    if v > best:
                                        best = v
                            dp[((t * 4 + dir) * 2 + phase) * cells + r * m + c] \
                                = 1 + best
    ans = 0
    for r in range(n):
        for c in range(m):
            if grid[r][c] == 1:
                ans = max(ans, 1)
                for dir in range(4):
                    nr, nc = r + DR[dir], c + DC[dir]
                    if 0 <= nr < n and 0 <= nc < m:
                        v = 1 + dp[((0 * 4 + dir) * 2 + 0) * cells + nr * m + nc]
                        if v > ans:
                            ans = v
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3459
    check = 0
    for _ in range(80):
        grid = []
        for _i in range(120):
            row = []
            for _j in range(120):
                seed, r = next_random(seed)
                v = r % 5
                row.append(1 if v == 0 else 2 if v % 2 == 1 else 0)
            grid.append(row)
        check = (check * 131 + len_of_v_diagonal(grid)) % 1000000007
    print(f"80 random cases: checksum {check}")


if __name__ == "__main__":
    main()

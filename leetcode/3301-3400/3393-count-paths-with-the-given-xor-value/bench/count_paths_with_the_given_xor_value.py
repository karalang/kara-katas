#!/usr/bin/env python3
# LeetCode #3393 bench -- Python: the star arm (iterative DP
# over the XOR dimension, one rolling row of 16 counts per
# column) on 24 random 300 x 300 grids from the LCG, values
# and k in 0..16 -- the constraint-size grid, so each case is
# 90000 cells x 16 XOR states. The checksum folds in each
# answer.

MOD = 1000000007


def count_paths_with_xor_value(grid, k):
    m = len(grid)
    n = len(grid[0])
    dp = [[0] * 16 for _ in range(n)]
    for i in range(m):
        for j in range(n):
            nxt = [0] * 16
            for x in range(16):
                above = dp[j][x] if i > 0 else 0
                left = dp[j - 1][x] if j > 0 else 0
                base = 1 if i == 0 and j == 0 and x == 0 else 0
                nxt[x ^ grid[i][j]] = (above + left + base) % MOD
            dp[j] = nxt
    return dp[n - 1][k]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3393
    check = 0
    for _ in range(24):
        seed, r = next_random(seed)
        k = r % 16
        grid = []
        for _i in range(300):
            row = []
            for _j in range(300):
                seed, r = next_random(seed)
                row.append(r % 16)
            grid.append(row)
        check = (check * 131 + count_paths_with_xor_value(grid, k)) % MOD
    print(f"24 random cases: checksum {check}")


if __name__ == "__main__":
    main()

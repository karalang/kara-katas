#!/usr/bin/env python3
# LeetCode #3418 bench -- Python: the star arm
# (rolling-row DP with three neutralization layers)
# on 5 grids from the LCG, each 500x500 (the
# constraint maximum) with values in -1000..1000.
# The checksum folds in each answer. Generation is
# inside the timed region.


def maximum_amount(coins):
    if not coins or not coins[0]:
        return 0
    m = len(coins)
    n = len(coins[0])
    neg = -1000000000
    prev = [[neg, neg, neg] for _ in range(n)]
    for i in range(m):
        cur = [[neg, neg, neg] for _ in range(n)]
        for j in range(n):
            v = coins[i][j]
            for k in range(3):
                if i == 0 and j == 0:
                    best = 0
                    best_prev_layer = 0
                else:
                    best = neg
                    best_prev_layer = neg
                    if i > 0:
                        best = max(best, prev[j][k])
                        if k > 0:
                            best_prev_layer = max(best_prev_layer, prev[j][k - 1])
                    if j > 0:
                        best = max(best, cur[j - 1][k])
                        if k > 0:
                            best_prev_layer = max(
                                best_prev_layer, cur[j - 1][k - 1]
                            )
                cand = best + v
                if v < 0 and k > 0:
                    cand = max(cand, best_prev_layer)
                cur[j][k] = cand
        prev = cur
    return prev[n - 1][2]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3418
    check = 0
    for _q in range(5):
        grid = []
        for _i in range(500):
            row = []
            for _j in range(500):
                seed, r = next_random(seed)
                row.append(r % 2001 - 1000)
            grid.append(row)
        got = maximum_amount(grid)
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"5 queries: checksum {check}")


if __name__ == "__main__":
    main()

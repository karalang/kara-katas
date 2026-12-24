#!/usr/bin/env python3
# LeetCode #3429 bench -- Python: the star arm (DP
# over equidistant pairs, 6 ordered colour-pair
# states) on 50 cost tables from the LCG, each
# n = 10000 houses by 3 colours with costs in
# 0..100000, inside the constraint box
# (n <= 10^5). The checksum folds in each answer.
# Generation is inside the timed region.

PAIRS = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]


def min_cost(n, cost):
    m = n // 2
    dp = [cost[0][a] + cost[n - 1][b] for a, b in PAIRS]
    for i in range(1, m):
        dp = [
            cost[i][a]
            + cost[n - 1 - i][b]
            + min(
                dp[p]
                for p, (pa, pb) in enumerate(PAIRS)
                if pa != a and pb != b
            )
            for a, b in PAIRS
        ]
    return min(dp)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3429
    check = 0
    for _q in range(50):
        cost = []
        for _i in range(10000):
            row = []
            for _j in range(3):
                seed, r = next_random(seed)
                row.append(r % 100001)
            cost.append(row)
        got = min_cost(10000, cost)
        check = (check * 131 + got) % 1000000007
    print(f"50 queries: checksum {check}")


if __name__ == "__main__":
    main()

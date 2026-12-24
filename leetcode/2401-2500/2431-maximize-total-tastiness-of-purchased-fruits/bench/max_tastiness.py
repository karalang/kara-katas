#!/usr/bin/env python3
# LeetCode #2431 bench -- Python: the star arm (in-place
# budget-by-coupons knapsack) on 100 random cases from the
# LCG: 40 fruits each, price and tastiness 1..30, budget 150,
# 5 coupons.


def max_tastiness(price, tastiness, max_amount, max_coupons):
    dp = [[0] * (max_coupons + 1) for _ in range(max_amount + 1)]
    for p, t in zip(price, tastiness):
        half = p // 2
        for a in range(max_amount, half - 1, -1):
            for c in range(max_coupons, -1, -1):
                best = dp[a][c]
                if a >= p:
                    best = max(best, t + dp[a - p][c])
                if c > 0:
                    best = max(best, t + dp[a - half][c - 1])
                dp[a][c] = best
    return dp[max_amount][max_coupons]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2431
    check = 0
    for _ in range(100):
        price = []
        tastiness = []
        for _ in range(40):
            seed, r = next_random(seed)
            price.append(1 + r % 30)
            seed, r = next_random(seed)
            tastiness.append(1 + r % 30)
        got = max_tastiness(price, tastiness, 150, 5)
        check = (check * 131 + got) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()

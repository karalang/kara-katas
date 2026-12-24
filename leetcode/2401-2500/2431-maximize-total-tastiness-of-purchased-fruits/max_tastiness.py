#!/usr/bin/env python3
# LeetCode #2431: Maximize Total Tastiness of Purchased Fruits --
# Python mirror of the star arm: a two-dimensional 0/1
# knapsack filled in place, dp[a][c] the most tastiness
# buyable spending at most a with at most c coupons. Both
# loops run downwards so no fruit is bought twice, free ones
# included (a zero coupon price reads dp[a][c - 1], untouched
# because c descends; a zero full price reads the cell itself
# before it is written).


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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 7
    price = []
    tastiness = []
    for _ in range(n):
        seed, r = next_random(seed)
        price.append(r % 13)
        seed, r = next_random(seed)
        tastiness.append(r % 16)
    seed, r = next_random(seed)
    max_amount = r % 26
    seed, r = next_random(seed)
    max_coupons = r % 5
    return seed, price, tastiness, max_amount, max_coupons


def main():
    shown = [
        max_tastiness([10, 20, 20], [5, 8, 8], 20, 1),
        max_tastiness([10, 15, 7], [5, 8, 20], 10, 2),
        max_tastiness([5], [7], 5, 0),
        max_tastiness([5], [7], 2, 1),
        max_tastiness([5], [7], 1, 1),
        max_tastiness([0], [9], 0, 0),
        max_tastiness([0, 0], [9, 4], 0, 0),
        max_tastiness([1, 1], [6, 10], 0, 1),
        max_tastiness([1, 1], [6, 10], 0, 2),
        max_tastiness([7], [10], 3, 1),
        max_tastiness([2, 100], [3, 50], 52, 1),
        max_tastiness([3, 4, 5], [4, 5, 6], 7, 0),
        max_tastiness([10, 10], [5, 6], 10, 5),
        max_tastiness([0, 5], [0, 3], 5, 0),
        max_tastiness([], [], 10, 2),
        max_tastiness([1000], [1000], 500, 1),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every basket of 0..4 fruits over six kinds
    # (price 0, 1 or 4 by tastiness 2 or 5), at budgets 0, 2, 4
    # and 7 with 0, 1 and 3 coupons: 1555 baskets x 12 settings
    check = 0
    total = 0
    for n in range(0, 5):
        for code in range(6 ** n):
            price = []
            tastiness = []
            rest = code
            for _ in range(n):
                kind = rest % 6
                rest //= 6
                p = kind % 3
                price.append(p * p)
                tastiness.append(2 + 3 * (kind // 3))
            for max_amount in (0, 2, 4, 7):
                for max_coupons in (0, 1, 3):
                    got = max_tastiness(price, tastiness, max_amount, max_coupons)
                    total += got
                    check = (check * 131 + got) % 1000000007
    print(f"big sweep: 18660 combos, {total} tastiness in all, checksum {check}")
    seed = 2431
    check = 0
    total = 0
    for _ in range(2000):
        seed, price, tastiness, max_amount, max_coupons = random_case(seed)
        got = max_tastiness(price, tastiness, max_amount, max_coupons)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} tastiness in all, checksum {check}")


if __name__ == "__main__":
    main()

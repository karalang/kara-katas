#!/usr/bin/env python3
# LeetCode #3652: Best Time to Buy
# and Sell Stock using Strategy --
# Python mirror of the star arm.
# Profit is the sum of strategy[i] *
# prices[i]; at most once, k
# consecutive days (k even) may be
# modified, the first k / 2 becoming
# 0 (hold) and the last k / 2
# becoming 1 (sell). A modification
# only touches its window, so the
# answer is the base profit plus the
# best window gain, with gain 0 for
# making no modification: inside a
# window every old action is erased
# and the sell half adds its prices.
# The first window's gain is summed
# directly and each slide applies
# three updates -- restore the day
# leaving the hold half, stop adding
# the day crossing into the hold
# half, erase-and-add the day
# entering the sell half. Outside
# the constraints there is no valid
# modification and the base profit
# is returned. The output is
# byte-identical to the Kara arms.


def max_profit(prices, strategy, k):
    base = sum(s * p for s, p
               in zip(strategy, prices))
    if (k < 2 or k > len(prices)
            or k % 2 != 0
            or len(strategy) != len(prices)):
        return base
    half = k // 2
    gain = 0
    for i in range(k):
        gain -= strategy[i] * prices[i]
        if i >= half:
            gain += prices[i]
    best_gain = max(0, gain)
    for start in range(1,
                       len(prices) - k + 1):
        gain += (strategy[start - 1]
                 * prices[start - 1])
        gain -= prices[start + half - 1]
        gain += (prices[start + k - 1]
                 - strategy[start + k - 1]
                 * prices[start + k - 1])
        best_gain = max(best_gain, gain)
    return base + best_gain


def fold(check, ans):
    return (check * 131 + ans + 1000) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    prices = [1 + (i * 7 + t * 11) % 20
              for i in range(12)]
    strategy = [(i * 3 + t * 5) % 3 - 1
                for i in range(12)]
    return prices, strategy, 2 + 2 * (t % 5)


def random_case(rng):
    n = 2 + rng.next() % 11
    k = 2 * (1 + rng.next() % (n // 2))
    prices = [1 + rng.next() % 50
              for _ in range(n)]
    strategy = [rng.next() % 3 - 1
                for _ in range(n)]
    return prices, strategy, k


def main():
    cases = [
        ([4, 2, 8], [-1, 0, 1], 2),
        ([5, 4, 3], [1, 1, 0], 2),
        ([10, 1], [-1, -1], 2),
        ([5, 7], [0, 1], 2),
        ([1, 100, 100, 1], [-1, -1, -1, -1], 2),
        ([3, 4, 5], [1, 1, 1], 2),
        ([3, 9, 4], [0, 0, 0], 2),
        ([100, 1, 1, 100], [-1, -1, -1, -1], 2),
        ([100000, 100000], [-1, -1], 2),
        ([8, 1, 9, 2, 7], [-1, -1, -1, -1, -1], 4),
        ([5, 5, 5, 5], [-1, -1, -1, -1], 2),
        ([1, 1, 50, 60], [1, 1, -1, -1], 2),
        ([2, 3], [0, 0], 2),
        ([9, 1], [1, 0], 2),
        ([9, 1], [-1, 0], 2),
        ([4, 3, 2, 1], [-1, -1, -1, -1], 4),
        ([4, 3, 2, 1], [0, 0, 1, 1], 4),
        ([1, 1], [-1, 1], 2),
        ([1, 1], [1, -1], 2),
        ([6, 2, 7, 3, 8, 4], [-1, 1, -1, 1, -1, 1], 4),
        ([6, 2, 7, 3, 8, 4], [1, -1, 1, -1, 1, -1], 6),
        ([10, 20, 30, 40], [0, 0, 0, 0], 4),
        ([40, 30, 20, 10], [1, 1, 1, 1], 4),
        ([7, 7, 7], [-1, 0, 1], 2),
    ]
    print(" ".join(
        str(max_profit(p, s, k))
        for p, s, k in cases))
    big = 0
    for t in range(200):
        p, s, k = big_case(t)
        big = fold(big, max_profit(p, s, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3652)
    check = 0
    for _ in range(1000):
        p, s, k = random_case(rng)
        check = fold(check,
                     max_profit(p, s, k))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

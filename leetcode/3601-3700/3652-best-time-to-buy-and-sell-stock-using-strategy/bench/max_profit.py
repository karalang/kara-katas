#!/usr/bin/env python3
# Bench for LeetCode #3652: the star
# arm on 200 cases generated in the
# loop. Each case has n = 20000 days
# drawn from the LCG seeded 3652 --
# state = (state * 1103515245 +
# 12345) % 2147483648, draw = state
# / 65536 -- continuing across cases.
# Per case, in order: k = 2 * (1 +
# draw % 5000), an even window of
# 2..10000 days; then prices uniform
# in 1..100000; then strategy
# uniform in -1..1. The star arm
# sums the base profit, builds the
# first window's gain, and slides it
# across the array with three O(1)
# updates per step, so every case is
# a full generation pass plus a full
# scan and no case can finish early.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans +
# 2000000001) % 1000000007, the
# offset keeping the fold positive
# since |ans| <= 20000 * 100000 =
# 2000000000, and prints "200 cases:
# checksum N".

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


def main():
    state = 3652
    check = 0
    for _case in range(200):
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 2 * (1 + (state // 65536)
                 % 5000)
        prices = []
        for _i in range(20000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            prices.append(
                1 + (state // 65536) % 100000)
        strategy = []
        for _i in range(20000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            strategy.append(
                (state // 65536) % 3 - 1)
        ans = max_profit(prices, strategy, k)
        check = (check * 131 + ans
                 + 2000000001) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()

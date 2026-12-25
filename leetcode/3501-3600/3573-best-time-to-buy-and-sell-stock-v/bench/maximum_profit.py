#!/usr/bin/env python3
# LeetCode #3573 bench -- Python: the
# star arm (rolling dynamic programming
# over neutral/long/short rows indexed by
# completed transactions, each day's rows
# computed from the previous day's only)
# on 40 cases of n = 1000 prices with k =
# 250, generated in the loop from the LCG
# (seed 3573, continuing across cases):
# each price combines two draws as (hi *
# 32768 + lo) % 1000000000 + 1.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer as check = (check *
# 131 + got % 1000000007) % 1000000007,
# reducing got first because a profit can
# exceed the modulus.

NEG = -1000000000000000000


def maximum_profit(prices, k):
    neutral = [NEG] * (k + 1)
    neutral[0] = 0
    long_pos = [NEG] * (k + 1)
    short_pos = [NEG] * (k + 1)
    next_neutral = [NEG] * (k + 1)
    next_long = [NEG] * (k + 1)
    next_short = [NEG] * (k + 1)
    for p in prices:
        for t in range(k + 1):
            best = neutral[t]
            if t > 0:
                best = max(best,
                           long_pos[t - 1] + p)
                best = max(best,
                           short_pos[t - 1] - p)
            next_neutral[t] = best
            if t < k:
                next_long[t] = max(
                    long_pos[t], neutral[t] - p)
                next_short[t] = max(
                    short_pos[t], neutral[t] + p)
            else:
                next_long[t] = NEG
                next_short[t] = NEG
        neutral, next_neutral = \
            next_neutral, neutral
        long_pos, next_long = \
            next_long, long_pos
        short_pos, next_short = \
            next_short, short_pos
    ans = 0
    for t in range(k + 1):
        ans = max(ans, neutral[t])
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next_random(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3573)
    check = 0
    for _ in range(40):
        prices = []
        for _ in range(1000):
            hi = rng.next_random()
            lo = rng.next_random()
            prices.append(
                (hi * 32768 + lo) % 1000000000 + 1)
        got = maximum_profit(prices, 250)
        check = (check * 131
                 + got % 1000000007) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()

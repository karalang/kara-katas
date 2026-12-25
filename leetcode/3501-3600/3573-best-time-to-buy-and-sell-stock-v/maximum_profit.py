#!/usr/bin/env python3
# LeetCode #3573: Best Time to Buy and
# Sell Stock V -- Python mirror of the
# star arm: rolling dynamic programming
# over three rows indexed by completed
# transactions. neutral[t] is the best
# profit with t transactions completed and
# no open position, long_pos[t] the best
# with t completed and a normal position
# open, and short_pos[t] the best with t
# completed and a short position open;
# unreachable states hold a very negative
# sentinel. Each day's rows are computed
# from the previous day's rows only, so an
# open and its close fall on different
# days and a new position cannot open on
# the day the previous one closed. The
# answer is the best neutral[t] over t <=
# k after the last day. The output is
# byte-identical to the Kara arms.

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


# ---- test harness
# ------------------------
# The same cases, big case and 1000 LCG
# random cases (seed 3573) as the Kara
# arms' harness, generated identically;
# every checksum folds each answer as
# check = (check * 131 + got %
# 1000000007) % 1000000007, reducing
# got first because a profit can exceed
# the modulus.


def fold_check(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next_random(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 2 + rng.next_random() % 8
    k = 1 + rng.next_random() % (n // 2)
    prices = [1 + rng.next_random() % 20
              for _ in range(n)]
    return prices, k


def main():
    cases = [
        ([1, 7, 9, 8, 2], 2),
        ([12, 16, 19, 19, 8, 1, 19, 13, 9], 3),
        ([5, 4, 3, 2, 1], 1),
        ([1, 2, 3, 4, 5], 1),
        ([1, 2, 3, 4, 5], 2),
        ([3, 3, 3], 1),
        ([2, 1], 1),
        ([1, 2], 1),
        ([10, 1, 10, 1, 10], 2),
        ([10, 1, 10, 1, 10], 1),
        ([1, 10, 1, 10], 2),
        ([1, 4, 2, 5, 3], 2),
        ([1000000000, 1], 1),
        ([7, 7], 1),
        ([5, 1, 5, 1, 5], 2),
        ([2, 8, 3, 9, 1, 7], 3),
    ]
    shown = [maximum_profit(p, k)
             for p, k in cases]
    print(" ".join(str(x) for x in shown))
    vals = [1, 2, 4, 7]
    big = 0
    for a in vals:
        for b in vals:
            for c in vals:
                for d in vals:
                    for e in vals:
                        for f in vals:
                            big = fold_check(
                                big,
                                maximum_profit(
                                    [a, b, c, d, e, f],
                                    2))
    print(f"big case: checksum {big}")
    rng = Lcg(3573)
    check = 0
    for _ in range(1000):
        prices, k = random_case(rng)
        check = fold_check(
            check, maximum_profit(prices, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()

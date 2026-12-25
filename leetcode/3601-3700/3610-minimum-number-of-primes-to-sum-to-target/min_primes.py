#!/usr/bin/env python3
# LeetCode #3610: Minimum Number of
# Primes to Sum to Target -- the star
# arm mirrored in Python. Given n and
# m, choose primes with repetition
# from the first m primes so they sum
# to exactly n, using as few primes as
# possible; return that count, or -1
# when no such choice exists.
#
# A prime larger than n can never
# appear in the sum, so sieve up to n
# and take the primes in increasing
# order, stopping after m of them. The
# minimum count is an unbounded
# knapsack: dp[s] is the fewest chosen
# primes summing to s, and each prime
# q in turn relaxes dp[s] to dp[s - q]
# + 1 for s from q to n -- coin-
# outer, sums ascending, which lets q
# be reused without limit. dp[n] still
# infinite means unreachable. Output
# is byte-identical to
# min_primes.kara.
#


def min_primes(n, m):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            j = p * p
            while j <= n:
                is_prime[j] = False
                j += p
        p += 1
    inf = 1000000
    dp = [inf] * (n + 1)
    dp[0] = 0
    taken = 0
    q = 2
    while q <= n and taken < m:
        if is_prime[q]:
            taken += 1
            for s in range(q, n + 1):
                if dp[s - q] + 1 < dp[s]:
                    dp[s] = dp[s - q] + 1
        q += 1
    if dp[n] >= inf:
        return -1
    return dp[n]


# ---- test harness
# ------------------------
# The same cases as the Kara harness:
# the three examples, the extras (n =
# 1 at m = 1 and m = 1000, the
# smallest sums, the m boundary at 11
# and 13, (27, 3), (60, 4), (59, 4),
# (100, 3), the n ceiling at m = 1 and
# m = 2, (2, 1000), (17, 1) against
# (17, 7)), then the 200 big cases (n
# in 200..1000, m in {1, 2}) and the
# 1000 random cases from the LCG (seed
# 3610), every checksum folding an
# answer as check = (check * 131 + ans
# + 1) % 1000000007.
#


def fold(check, ans):
    return (check * 131 + ans + 1) \
        % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    n = 200 + rng.next() % 801
    m = 1 + rng.next() % 2
    return n, m


def random_case(rng):
    if rng.next() % 2 == 0:
        n = 1 + rng.next() % 36
        m = 1 + rng.next() % 12
        return n, m
    n = 1 + rng.next() % 120
    m = 1 + rng.next() % 3
    return n, m


def main():
    cases = [
        (10, 2),
        (15, 5),
        (7, 6),
        (1, 1),
        (1, 1000),
        (2, 1),
        (3, 1),
        (3, 2),
        (4, 1),
        (4, 2),
        (5, 2),
        (6, 1),
        (6, 2),
        (7, 2),
        (8, 2),
        (9, 2),
        (11, 4),
        (11, 5),
        (13, 5),
        (13, 6),
        (27, 3),
        (60, 4),
        (59, 4),
        (100, 3),
        (1000, 1),
        (999, 1),
        (1000, 2),
        (999, 2),
        (2, 1000),
        (17, 1),
        (17, 7),
    ]
    print(" ".join(str(min_primes(*c))
                   for c in cases))
    rng = Lcg(3610)
    big = 0
    for _ in range(200):
        big = fold(big,
                   min_primes(*big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3610)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            min_primes(*random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()

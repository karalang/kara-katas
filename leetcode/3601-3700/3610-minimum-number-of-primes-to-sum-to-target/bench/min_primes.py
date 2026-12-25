#!/usr/bin/env python3
# Bench for LeetCode #3610: the star
# arm on 500 queries generated in the
# loop from the LCG seeded 3610 --
# state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536
# -- continuing across queries. Each
# query draws n uniform in 1..1000 and
# then m uniform in 1..1000, so the
# sieve and the unbounded- knapsack DP
# run at ceiling scale with the
# usable-prime count min(m, pi(n))
# varying per query. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans
# + 1) % 1000000007 and prints "500
# cases: checksum N".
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


def main():
    state = 3610
    check = 0
    for _ in range(500):
        state = (state * 1103515245
                 + 12345) % 2147483648
        n = 1 + (state // 65536) % 1000
        state = (state * 1103515245
                 + 12345) % 2147483648
        m = 1 + (state // 65536) % 1000
        ans = min_primes(n, m)
        check = (check * 131 + ans + 1) \
            % 1000000007
    print(f"500 cases: checksum {check}")


if __name__ == "__main__":
    main()

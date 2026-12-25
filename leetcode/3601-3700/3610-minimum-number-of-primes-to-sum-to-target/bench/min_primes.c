/*
 * Bench for LeetCode #3610: the
 * star arm on 500 queries
 * generated in the loop from the
 * LCG seeded 3610 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state /
 * 65536 -- continuing across
 * queries. Each query draws n
 * uniform in 1..1000 and then m
 * uniform in 1..1000, so the
 * sieve and the unbounded-
 * knapsack DP run at ceiling
 * scale with the usable-prime
 * count min(m, pi(n)) varying
 * per query. Generation is
 * inside the timed region for
 * every implementation. The sink
 * folds every answer as check =
 * (check * 131 + ans + 1) %
 * 1000000007 and prints "500
 * cases: checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static i64 min_primes(i64 n, i64 m) {
    char *is_prime =
        malloc((size_t)(n + 1));
    for (i64 i = 0; i <= n; i++) {
        is_prime[i] = 1;
    }
    is_prime[0] = 0;
    is_prime[1] = 0;
    for (i64 p = 2; p * p <= n; p++) {
        if (is_prime[p]) {
            for (i64 j = p * p; j <= n;
                    j += p) {
                is_prime[j] = 0;
            }
        }
    }
    i64 inf = 1000000;
    i64 *dp = malloc(
        (size_t)(n + 1) * sizeof(i64));
    for (i64 i = 0; i <= n; i++) {
        dp[i] = inf;
    }
    dp[0] = 0;
    i64 taken = 0;
    for (i64 q = 2; q <= n && taken < m;
            q++) {
        if (is_prime[q]) {
            taken += 1;
            for (i64 s = q; s <= n; s++) {
                if (dp[s - q] + 1 < dp[s]) {
                    dp[s] = dp[s - q] + 1;
                }
            }
        }
    }
    i64 ans = dp[n] >= inf ? -1 : dp[n];
    free(is_prime);
    free(dp);
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3610;
    i64 check = 0;
    for (i64 i = 0; i < 500; i++) {
        i64 n = 1
            + next_random(&state) % 1000;
        i64 m = 1
            + next_random(&state) % 1000;
        i64 ans = min_primes(n, m);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    printf("500 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

// LeetCode #3405 bench -- C: the star arm (factorial and
// inverse-factorial tables precomputed up to n on every
// call, then C(n - 1, k) * m * (m - 1) ^ (n - k - 1) mod
// 1e9 + 7) on 200 queries from the LCG, each at
// n = 100000 with m in 1..100000 and k in 0..99999, so
// every call rebuilds both 100001-entry tables. The
// checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static long long pow_mod(long long base, long long exp) {
    long long result = 1;
    long long b = base % MOD;
    long long e = exp;
    while (e > 0) {
        if (e % 2 == 1) {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static long long count_good_arrays(long long n, long long m, long long k) {
    long long *fact = malloc((size_t)(n + 1) * sizeof(long long));
    long long *inv_fact = malloc((size_t)(n + 1) * sizeof(long long));
    fact[0] = 1;
    for (long long i = 1; i <= n; i++) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    inv_fact[n] = pow_mod(fact[n], MOD - 2);
    for (long long i = n; i >= 1; i--) {
        inv_fact[i - 1] = inv_fact[i] * i % MOD;
    }
    long long comb = fact[n - 1] * inv_fact[k] % MOD * inv_fact[n - 1 - k] % MOD;
    long long answer = comb * (m % MOD) % MOD * pow_mod(m - 1, n - k - 1) % MOD;
    free(fact);
    free(inv_fact);
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3405;
    long long check = 0;
    for (int q = 0; q < 200; q++) {
        long long m = 1 + next_random(&seed) % 100000;
        long long k = next_random(&seed) % 100000;
        check = (check * 131 + count_good_arrays(100000, m, k)) % 1000000007;
    }
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

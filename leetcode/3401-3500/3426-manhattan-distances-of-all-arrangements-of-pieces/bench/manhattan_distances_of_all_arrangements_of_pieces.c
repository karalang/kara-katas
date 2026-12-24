// LeetCode #3426 bench -- C: the star arm (closed form
// with factorial and inverse-factorial tables rebuilt
// up to mn on every call) on 200 queries from the LCG,
// each with m in 100..1000, n = 100000 / m so mn is just
// under the 100000 constraint, and k in 2..mn. The
// checksum folds in each answer. Generation is inside
// the timed region.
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

static long long distance_sum(long long m, long long n, long long k) {
    if (k < 2 || k > m * n) {
        return 0;
    }
    long long cells = m * n;
    long long *fact = malloc((cells + 1) * sizeof(long long));
    long long *inv_fact = malloc((cells + 1) * sizeof(long long));
    fact[0] = 1;
    for (long long i = 1; i <= cells; i++) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    inv_fact[cells] = pow_mod(fact[cells], MOD - 2);
    for (long long i = cells; i >= 1; i--) {
        inv_fact[i - 1] = inv_fact[i] * i % MOD;
    }
    long long comb = fact[cells - 2] * inv_fact[k - 2] % MOD
                     * inv_fact[cells - k] % MOD;
    long long row_tri = (m + 1) * m * (m - 1) / 6;
    long long col_tri = (n + 1) * n * (n - 1) / 6;
    long long pair = (n % MOD) * (n % MOD) % MOD * (row_tri % MOD) % MOD
                     + (m % MOD) * (m % MOD) % MOD * (col_tri % MOD) % MOD;
    free(fact);
    free(inv_fact);
    return comb * (pair % MOD) % MOD;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3426;
    long long check = 0;
    for (int q = 0; q < 200; q++) {
        long long m = 100 + next_random(&seed) % 901;
        long long n = 100000 / m;
        long long k = 2 + next_random(&seed) % (m * n - 1);
        long long got = distance_sum(m, n, k);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

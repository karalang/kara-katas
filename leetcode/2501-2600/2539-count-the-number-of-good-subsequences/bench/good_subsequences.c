/* LeetCode #2539 bench -- C: the star arm (count by letter
   frequency, factorials and inverse factorials) on 200
   random cases from the LCG: 1..10000 letters each (the
   constraint maximum), drawn from the first 1..4 letters
   so frequencies run into the thousands and the factorial
   tables and k sweep are exercised. The string lives in a
   fixed buffer where the others allocate per case; the
   factorial tables are malloc'd per case. */
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static long long powmod(long long base, long long exp) {
    long long b = base % MOD;
    long long e = exp;
    long long result = 1;
    while (e > 0) {
        if (e % 2 == 1) {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static long long count_good_subsequences(const char *s, long long n) {
    long long counts[26] = {0};
    for (long long i = 0; i < n; i++) {
        counts[s[i] - 'a'] += 1;
    }
    long long max_freq = 0;
    for (int c = 0; c < 26; c++) {
        if (counts[c] > max_freq) {
            max_freq = counts[c];
        }
    }
    if (max_freq == 0) {
        return 0;
    }
    long long *fact = malloc(sizeof(long long) * (size_t)(max_freq + 1));
    long long *inv_fact = malloc(sizeof(long long) * (size_t)(max_freq + 1));
    fact[0] = 1;
    for (long long i = 1; i < max_freq + 1; i++) {
        fact[i] = fact[i - 1] * i % MOD;
    }
    inv_fact[max_freq] = powmod(fact[max_freq], MOD - 2);
    for (long long i = max_freq; i > 0; i--) {
        inv_fact[i - 1] = inv_fact[i] * i % MOD;
    }
    long long ans = 0;
    for (long long k = 1; k < max_freq + 1; k++) {
        long long prod = 1;
        for (int c = 0; c < 26; c++) {
            long long cnt = counts[c];
            if (cnt >= k) {
                long long comb = fact[cnt] * inv_fact[k] % MOD
                    * inv_fact[cnt - k] % MOD;
                prod = prod * (1 + comb) % MOD;
            }
        }
        ans = (ans + prod - 1 + MOD) % MOD;
    }
    free(fact);
    free(inv_fact);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2539;
    long long check = 0;
    static char s[10000];
    for (int c = 0; c < 200; c++) {
        long long n = 1 + next_random(&seed) % 10000;
        long long letters = 1 + next_random(&seed) % 4;
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('a' + next_random(&seed) % letters);
        }
        long long got = count_good_subsequences(s, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}

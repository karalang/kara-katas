// LeetCode #3463 bench -- C: the star arm (binomial
// coefficients modulo 10 via Lucas's theorem mod 2 and
// mod 5, lifted by CRT) on 20 random digit strings from
// the LCG, each exactly 100000 digits, the constraint
// maximum. The checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static long long small_binom(long long n, long long k) {
    if (k < 0 || k > n) return 0;
    long long kk = k > n - k ? n - k : k;
    long long r = 1;
    for (long long t = 1; t <= kk; t++) {
        r = r * (n - kk + t) / t;
    }
    return r;
}

static long long binom_mod10(long long m, long long i) {
    long long mod2 = (i & m) == i ? 1 : 0;
    long long mod5 = 1;
    long long mm = m, ii = i;
    while (mm > 0 || ii > 0) {
        long long md = mm % 5, id = ii % 5;
        if (id > md) {
            mod5 = 0;
            break;
        }
        mod5 = mod5 * small_binom(md, id) % 5;
        mm /= 5;
        ii /= 5;
    }
    return mod5 % 2 == mod2 ? mod5 : mod5 + 5;
}

static int has_same_digits(const char *s, long long n) {
    long long *digits = malloc((size_t)n * sizeof(long long));
    long long *coeffs = malloc((size_t)n * sizeof(long long));
    for (long long i = 0; i < n; i++) digits[i] = s[i] - '0';
    long long m = n - 2;
    for (long long i = 0; i <= m; i++) coeffs[i] = binom_mod10(m, i);
    long long left = 0, right = 0;
    for (long long i = 0; i <= m; i++) {
        left += coeffs[i] * digits[i];
        right += coeffs[i] * digits[i + 1];
    }
    free(digits);
    free(coeffs);
    return left % 10 == right % 10;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3463;
    long long check = 0;
    char *s = malloc(100000);
    for (int c = 0; c < 20; c++) {
        for (long long i = 0; i < 100000; i++) {
            s[i] = (char)('0' + next_random(&seed) % 10);
        }
        check = (check * 131 + has_same_digits(s, 100000)) % 1000000007;
    }
    free(s);
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}

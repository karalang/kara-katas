/*
 * Bench for LeetCode #3677: the star arm on
 * 200000 cases generated in the loop. Each
 * case takes two steps of the LCG seeded 3677,
 * state = (state * 1103515245 + 12345) %
 * 2147483648, giving a and b, and combines
 * them as n = (a % 1000000) * 1000000000 +
 * (b % 1000000000), so n ranges over
 * 0..10^15, touching the constraint ceiling's
 * scale. Each case runs the full star arm, the
 * prefix-mirror closed form. Generation is
 * inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + ans) % 1000000007
 * and prints "200000 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL

static i64 count_binary_palindromes(i64 n) {
    if (n == 0) return 1;
    i64 len = 64 - __builtin_clzll(
        (unsigned long long)n);
    i64 half = (len + 1) / 2;
    i64 shift = len - half;
    i64 prefix = n >> shift;
    i64 m = len - 1;
    i64 shorter;
    if (m == 0) {
        shorter = 0;
    } else if (m % 2 == 0) {
        shorter = (1LL << (m / 2 + 1)) - 2;
    } else {
        shorter = 3 * (1LL << (m / 2)) - 2;
    }
    i64 x = (len % 2 == 0) ? prefix : prefix / 2;
    i64 rev = 0;
    for (i64 i = 0; i < shift; i++) {
        rev = rev * 2 + ((x >> i) & 1);
    }
    i64 pal = (prefix << shift) | rev;
    i64 ans = 1 + shorter
        + (prefix - (1LL << (half - 1)));
    if (pal <= n) ans += 1;
    return ans;
}

int main(void) {
    i64 state = 3677;
    i64 check = 0;
    for (i64 c = 0; c < 200000; c++) {
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 a = state;
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 b = state;
        i64 n = (a % 1000000) * 1000000000
            + (b % 1000000000);
        i64 ans = count_binary_palindromes(n);
        check = (check * 131 + ans) % MOD;
    }
    printf("200000 cases: checksum %lld\n",
        check);
    return 0;
}

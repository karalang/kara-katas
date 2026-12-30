/*
 * Bench for LeetCode #3699: the star arm on
 * 20 cases generated in the loop. The LCG
 * seeded 3699 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case draws
 * a length n uniform in 250..500, a width m
 * uniform in 250..500 and l uniform in
 * 1..1500 (so r = l + m - 1 stays within the
 * 2000 ceiling), about 2.47 million DP cells
 * in all. Each case runs the symmetry-folded
 * suffix DP: one up array, a reverse suffix
 * pass and a forward copy per round, the
 * answer twice the final sum modulo 10^9 + 7;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * answer with fold(check, ans), where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "20 cases: checksum
 * N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 zig_zag_arrays(i64 n, i64 l, i64 r) {
    i64 m = r - l + 1;
    if (n <= 0 || m <= 0) return 0;
    if (n == 1) return m % 1000000007;
    i64 *up = malloc((size_t)m * sizeof(i64));
    i64 *suf = malloc((size_t)(m + 1)
        * sizeof(i64));
    for (i64 i = 0; i < m; i++) up[i] = 1;
    suf[m] = 0;
    for (i64 round = 1; round < n; round++) {
        i64 run = 0;
        for (i64 i = m - 1; i >= 0; i--) {
            run = (run + up[i]) % 1000000007;
            suf[i] = run;
        }
        for (i64 j = 0; j < m; j++) {
            up[j] = suf[m - j];
        }
    }
    i64 total = 0;
    for (i64 i = 0; i < m; i++) {
        total = (total + up[i]) % 1000000007;
    }
    free(up);
    free(suf);
    return (2 * total) % 1000000007;
}

int main(void) {
    i64 state = 3699;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 n = 250 + (state / 65536) % 251;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 m = 250 + (state / 65536) % 251;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 l = 1 + (state / 65536) % 1500;
        i64 ans = zig_zag_arrays(n, l, l + m - 1);
        check = (check * 131 + ans) % 1000000007;
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}

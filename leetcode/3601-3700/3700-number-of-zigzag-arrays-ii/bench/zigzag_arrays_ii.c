/*
 * Bench for LeetCode #3700: the star arm on 16
 * cases generated in the loop. The LCG seeded
 * 3700 -- state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continues across cases, and each case draws m
 * uniform in 28..36 then n = 1000000000 - draw
 * % 1000000, just below the n ceiling, with l =
 * 1 and r = m. Each case runs the symmetry-
 * reduced matrix exponentiation: the m by m
 * matrix T[y][z] = 1 exactly when y + z > m -
 * 1, applied to the length-2 up-count vector
 * A[y] = y by binary exponentiation over n - 2,
 * answering 2 * sum(A) modulo 1000000007;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * answer with fold(check, ans), where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "16 cases: checksum
 * N".
 *
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXM 75

static i64 base[MAXM][MAXM];
static i64 squared[MAXM][MAXM];
static i64 vec[MAXM];
static i64 next_vec[MAXM];

static void mat_mul(i64 m) {
    for (i64 i = 0; i < m; i++) {
        for (i64 j = 0; j < m; j++)
            squared[i][j] = 0;
        i64 since = 0;
        for (i64 k = 0; k < m; k++) {
            i64 aik = base[i][k];
            if (aik != 0) {
                for (i64 j = 0; j < m; j++)
                    squared[i][j] += aik * base[k][j];
                since += 1;
                if (since == 8) {
                    for (i64 j = 0; j < m; j++)
                        squared[i][j] %= MOD;
                    since = 0;
                }
            }
        }
        for (i64 j = 0; j < m; j++)
            squared[i][j] %= MOD;
    }
    memcpy(base, squared, sizeof(base));
}

static i64 zigzag_arrays_ii(i64 n, i64 l, i64 r) {
    i64 m = r - l + 1;
    if (n <= 0 || m <= 0) return 0;
    if (n == 1) return m % MOD;
    for (i64 y = 0; y < m; y++) {
        for (i64 z = 0; z < m; z++)
            base[y][z] = (y + z > m - 1) ? 1 : 0;
        vec[y] = y;
    }
    i64 e = n - 2;
    while (e > 0) {
        if (e & 1) {
            for (i64 i = 0; i < m; i++) {
                i64 acc = 0;
                for (i64 k = 0; k < m; k++)
                    acc = (acc + base[i][k] * vec[k]) % MOD;
                next_vec[i] = acc;
            }
            for (i64 i = 0; i < m; i++)
                vec[i] = next_vec[i];
        }
        e >>= 1;
        if (e > 0) mat_mul(m);
    }
    i64 total = 0;
    for (i64 y = 0; y < m; y++)
        total = (total + vec[y]) % MOD;
    return (2 * total) % MOD;
}

int main(void) {
    i64 state = 3700;
    i64 check = 0;
    for (i64 c = 0; c < 16; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 m = 28 + (state / 65536) % 9;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 n = 1000000000
            - (state / 65536) % 1000000;
        i64 ans = zigzag_arrays_ii(n, 1, m);
        check = (check * 131 + ans) % MOD;
    }
    printf("16 cases: checksum %lld\n", check);
    return 0;
}

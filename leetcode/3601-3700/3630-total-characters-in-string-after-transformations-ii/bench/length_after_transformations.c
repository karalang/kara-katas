/*
 * Bench for LeetCode #3630: the star
 * arm on 6 queries, each a
 * 100000-character lowercase string
 * (the constraint ceiling) with a
 * nums array whose entries are
 * uniform in 1..25 and a t just
 * below 10^9 (the constraint
 * ceiling), all generated in the
 * loop from the LCG seeded 3630 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state
 * / 65536 -- continuing across
 * queries. Per query the draws are
 * the 100000 characters ('a' + draw
 * % 26), then the 26 nums entries
 * (1 + draw % 25), then t
 * (1000000000 - draw % 1000000), so
 * every query runs the full binary
 * exponentiation at about thirty
 * matrix multiplications.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + got) %
 * 1000000007 and prints "6 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static void mat_mul(i64 a[26][26],
        i64 b[26][26], i64 c[26][26]) {
    for (int i = 0; i < 26; i++) {
        i64 row[26] = {0};
        int since = 0;
        for (int j = 0; j < 26; j++) {
            i64 aij = a[i][j];
            if (aij != 0) {
                for (int k = 0; k < 26; k++) {
                    row[k] += aij * b[j][k];
                }
                since += 1;
                if (since == 8) {
                    for (int k = 0; k < 26; k++) {
                        row[k] %= 1000000007LL;
                    }
                    since = 0;
                }
            }
        }
        for (int k = 0; k < 26; k++) {
            row[k] %= 1000000007LL;
            c[i][k] = row[k];
        }
    }
}

static i64 length_after_transformations(
        const char *s, i64 n, i64 t,
        const i64 *nums) {
    static i64 base[26][26];
    static i64 result[26][26];
    static i64 tmp[26][26];
    memset(base, 0, sizeof(base));
    memset(result, 0, sizeof(result));
    for (int c = 0; c < 26; c++) {
        for (i64 j = 1; j < nums[c] + 1; j++) {
            base[c][(c + j) % 26] = 1;
        }
        result[c][c] = 1;
    }
    i64 e = t;
    while (e > 0) {
        if (e & 1) {
            mat_mul(result, base, tmp);
            memcpy(result, tmp, sizeof(result));
        }
        e >>= 1;
        if (e > 0) {
            mat_mul(base, base, tmp);
            memcpy(base, tmp, sizeof(base));
        }
    }
    i64 cnt[26] = {0};
    for (i64 i = 0; i < n; i++) {
        cnt[s[i] - 'a'] += 1;
    }
    i64 ans = 0;
    for (int c = 0; c < 26; c++) {
        if (cnt[c] != 0) {
            i64 row_sum = 0;
            for (int d = 0; d < 26; d++) {
                row_sum = (row_sum
                    + result[c][d])
                    % 1000000007LL;
            }
            ans = (ans + cnt[c] * row_sum)
                % 1000000007LL;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    char *s = malloc(100000);
    i64 state = 3630;
    i64 check = 0;
    for (int q = 0; q < 6; q++) {
        for (i64 i = 0; i < 100000; i++) {
            i64 r = next_random(&state);
            s[i] = (char)('a' + r % 26);
        }
        i64 nums[26];
        for (int i = 0; i < 26; i++) {
            nums[i] = next_random(&state)
                % 25 + 1;
        }
        i64 t = 1000000000LL
            - next_random(&state) % 1000000;
        check = (check * 131
            + length_after_transformations(
                s, 100000, t, nums))
            % 1000000007LL;
    }
    printf("6 cases: checksum %lld\n",
        (long long)check);
    free(s);
    return 0;
}

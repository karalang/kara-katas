/*
 * Bench for LeetCode #3603: the star arm
 * on 40 cases generated in the loop. Each
 * case is a 316x316 grid (99856 cells,
 * inside the m * n <= 10^5 constraint)
 * whose wait costs are drawn row-major
 * from the LCG seeded 3603 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536, wait =
 * draw % 100000 -- continuing across
 * cases. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + ans + 2) % 1000000007
 * and prints "40 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 min_cost(i64 m, i64 n,
                    const i64 *wait) {
    if (m < 1 || n < 1) return -1;
    const i64 inf = 1000000000000LL;
    i64 *dp = malloc((size_t)n * sizeof(i64));
    for (i64 j = 0; j < n; j++) dp[j] = inf;
    for (i64 i = 0; i < m; i++) {
        for (i64 j = 0; j < n; j++) {
            if (i == 0 && j == 0) {
                dp[j] = 1;
                continue;
            }
            i64 best = inf;
            if (i > 0) {
                i64 w = (i == 1 && j == 0)
                    ? 0 : wait[(i - 1) * n + j];
                if (dp[j] + w < best)
                    best = dp[j] + w;
            }
            if (j > 0) {
                i64 w = (i == 0 && j == 1)
                    ? 0 : wait[i * n + j - 1];
                if (dp[j - 1] + w < best)
                    best = dp[j - 1] + w;
            }
            dp[j] = best + (i + 1) * (j + 1);
        }
    }
    i64 ans = dp[n - 1];
    free(dp);
    return ans;
}

int main(void) {
    i64 state = 3603;
    i64 check = 0;
    i64 *wait = malloc((size_t)316 * 316
                       * sizeof(i64));
    for (i64 c = 0; c < 40; c++) {
        for (i64 k = 0; k < 316 * 316; k++) {
            state = (state * 1103515245
                     + 12345) % 2147483648;
            wait[k] = (state / 65536) % 100000;
        }
        i64 ans = min_cost(316, 316, wait);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    free(wait);
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

/*
 * Bench for LeetCode #3647: the star arm
 * (reachable load-pair grid, both loads
 * scanned downward per item) on 24 cases
 * generated in the loop. Each case has 10
 * items with weights 70 + draw % 31 and
 * capacities w1 = w2 = 300, the capacity
 * ceiling, drawn from the LCG seeded 3647
 * (state = (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Ten heavy items
 * rather than 100 light ones: at 100 items
 * the subset sums are so dense that every
 * answer saturates at 600 and the sink
 * stops discriminating, while 10 items of
 * weight 70..100 keep the grid at the full
 * 301 x 301 ceiling and the answers spread
 * over 520..593, none of them full.
 * Generation is inside the timed region for
 * every implementation. The sink folds every
 * answer as check = (check * 131 + ans) %
 * 1000000007 and prints "24 cases: checksum
 * N".
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static i64 max_weight(const i64 *weights,
        i64 n, i64 w1, i64 w2) {
    i64 stride = w2 + 1;
    char *dp = calloc(
        (size_t)((w1 + 1) * stride), 1);
    dp[0] = 1;
    for (i64 i = 0; i < n; i++) {
        i64 x = weights[i];
        for (i64 a = w1; a >= 0; a--) {
            for (i64 b = w2; b >= 0; b--) {
                if (dp[a * stride + b]) {
                    if (a + x <= w1) {
                        dp[(a + x) * stride + b]
                            = 1;
                    }
                    if (b + x <= w2) {
                        dp[a * stride + b + x]
                            = 1;
                    }
                }
            }
        }
    }
    i64 best = 0;
    for (i64 a = 0; a <= w1; a++) {
        for (i64 b = 0; b <= w2; b++) {
            if (dp[a * stride + b]
                    && a + b > best) {
                best = a + b;
            }
        }
    }
    free(dp);
    return best;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 state = 3647;
    i64 check = 0;
    for (int c = 0; c < 24; c++) {
        i64 weights[10];
        for (int i = 0; i < 10; i++) {
            weights[i] =
                70 + next_random(&state) % 31;
        }
        i64 ans = max_weight(weights, 10,
            300, 300);
        check = (check * 131 + ans)
            % 1000000007LL;
    }
    printf("24 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

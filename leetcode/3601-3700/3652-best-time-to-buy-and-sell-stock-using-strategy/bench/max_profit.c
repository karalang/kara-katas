/*
 * Bench for LeetCode #3652: the star
 * arm on 200 cases generated in the
 * loop. Each case has n = 20000 days
 * drawn from the LCG seeded 3652 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state
 * / 65536 -- continuing across cases.
 * Per case, in order: k = 2 * (1 +
 * draw % 5000), an even window of
 * 2..10000 days; then prices uniform
 * in 1..100000; then strategy
 * uniform in -1..1. The star arm
 * sums the base profit, builds the
 * first window's gain, and slides it
 * across the array with three O(1)
 * updates per step, so every case is
 * a full generation pass plus a full
 * scan and no case can finish early.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans +
 * 2000000001) % 1000000007, the
 * offset keeping the fold positive
 * since |ans| <= 20000 * 100000 =
 * 2000000000, and prints "200 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define N 20000

static i64 prices[N];
static i64 strategy[N];

static i64 max_profit(i64 n, i64 k) {
    i64 base = 0;
    for (i64 i = 0; i < n; i++) {
        base += strategy[i] * prices[i];
    }
    if (k < 2 || k > n || k % 2 != 0) {
        return base;
    }
    i64 half = k / 2;
    i64 gain = 0;
    for (i64 i = 0; i < k; i++) {
        gain -= strategy[i] * prices[i];
        if (i >= half) {
            gain += prices[i];
        }
    }
    i64 best_gain = gain > 0 ? gain : 0;
    for (i64 start = 1; start < n - k + 1;
            start++) {
        gain += strategy[start - 1]
            * prices[start - 1];
        gain -= prices[start + half - 1];
        gain += prices[start + k - 1]
            - strategy[start + k - 1]
                * prices[start + k - 1];
        if (gain > best_gain) {
            best_gain = gain;
        }
    }
    return base + best_gain;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3652;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        i64 k = 2 * (1
            + next_random(&state) % 5000);
        for (i64 i = 0; i < N; i++) {
            prices[i] = 1
                + next_random(&state) % 100000;
        }
        for (i64 i = 0; i < N; i++) {
            strategy[i] =
                next_random(&state) % 3 - 1;
        }
        i64 ans = max_profit(N, k);
        check = (check * 131 + ans
            + 2000000001LL) % 1000000007;
    }
    printf("200 cases: checksum %lld\n",
        check);
    return 0;
}

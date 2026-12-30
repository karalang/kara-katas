/*
 * Bench for LeetCode #3693: the star arm on
 * 20 cases generated in the loop. The LCG
 * seeded 3693 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is a
 * staircase of 100000 steps, the constraint
 * ceiling, each landing cost 1 + draw % 10000
 * after one LCG step, so costs span the full
 * 1..10000 range and the optimum mixes jump
 * lengths to skip expensive steps. Each case
 * runs the rolling three-value DP over the
 * generated array; generation is inside the
 * timed region for every implementation. The
 * sink folds each answer as fold(check,
 * answer), where fold(check, v) = (check *
 * 131 + v) % 1000000007, and prints "20
 * cases: checksum N".
 *
 * The C mirror keeps the generated costs in
 * a static buffer where the other mirrors
 * allocate a vector per case; the DP itself
 * is the same rolling three values.
 */

#include <stdio.h>

typedef long long i64;

#define N 100000

static i64 costs[N];

static i64 climb_stairs_ii(i64 n) {
    i64 steps = n < N ? n : N;
    if (steps <= 0) return 0;
    const i64 inf = 4000000000000000000LL;
    i64 prev1 = 0;
    i64 prev2 = inf;
    i64 prev3 = inf;
    for (i64 j = 1; j <= steps; j++) {
        i64 best = prev1 + 1;
        if (prev2 + 4 < best)
            best = prev2 + 4;
        if (prev3 + 9 < best)
            best = prev3 + 9;
        i64 cur = costs[j - 1] + best;
        prev3 = prev2;
        prev2 = prev1;
        prev1 = cur;
    }
    return prev1;
}

int main(void) {
    i64 state = 3693;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            costs[i] = 1
                + (state / 65536) % 10000;
        }
        i64 ans = climb_stairs_ii(N);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("20 cases: checksum %lld\n",
        check);
    return 0;
}

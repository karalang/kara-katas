/*
 * Bench for LeetCode #3683: the star arm on
 * 20000 cases generated in the loop. Each case
 * is 100 tasks -- the length ceiling -- with
 * start and duration each in 1..100, the full
 * value range, drawn two per task from the LCG
 * seeded 3683, state = (state * 1103515245 +
 * 12345) % 2147483648, value = 1 + (state /
 * 65536) % 100. Each case runs the full star
 * arm: map every task to its finish s + t and
 * take the minimum. Generation is inside the
 * timed region for every implementation. The
 * sink folds every answer as check = (check *
 * 131 + ans) % 1000000007 and prints "20000
 * cases: checksum N".
 *
 *
 * The C mirror keeps the tasks in a flat static
 * array of start/duration pairs where the other
 * mirrors allocate a vector of vectors per
 * case; the generation and the map-to-finish
 * minimum scan are the same.
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 100

static i64 starts[MAXN];
static i64 durations[MAXN];

static i64 earliest_time(i64 n) {
    i64 best = starts[0] + durations[0];
    for (i64 i = 1; i < n; i++) {
        i64 finish = starts[i] + durations[i];
        if (finish < best) best = finish;
    }
    return best;
}

int main(void) {
    i64 state = 3683;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            starts[i] = 1 + (state / 65536) % 100;
            state = (state * 1103515245
                + 12345) % 2147483648;
            durations[i] =
                1 + (state / 65536) % 100;
        }
        i64 ans = earliest_time(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("20000 cases: checksum %lld\n", check);
    return 0;
}

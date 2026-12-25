/*
 * Bench for LeetCode #3616: the
 * star arm on 50 queries, each an
 * array of 100000 ranks generated
 * in the loop from the LCG seeded
 * 3616 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 --
 * continuing across queries, each
 * rank drawn as draw % 100000 + 1.
 * Generation is inside the timed
 * region for every implementation.
 * The sink folds every answer as
 * check = (check * 131 + ans + 1) %
 * 1000000007 and prints "50 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static i64 total_replacements(
        const i64 *ranks, i64 n) {
    if (n == 0) {
        return 0;
    }
    i64 best = ranks[0];
    i64 ans = 0;
    for (i64 i = 1; i < n; i++) {
        if (ranks[i] < best) {
            best = ranks[i];
            ans += 1;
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
    i64 *ranks = malloc(
        100000 * sizeof(i64));
    i64 state = 3616;
    i64 check = 0;
    for (int q = 0; q < 50; q++) {
        for (i64 i = 0; i < 100000; i++) {
            ranks[i] =
                next_random(&state)
                    % 100000 + 1;
        }
        check = (check * 131
            + total_replacements(ranks,
                100000) + 1)
            % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n",
        (long long)check);
    free(ranks);
    return 0;
}

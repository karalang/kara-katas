/*
 * Bench for LeetCode #3675: the star arm on 120
 * cases generated in the loop. Each case is a
 * string of n = 25000 lowercase letters drawn from
 * the LCG seeded 3675 -- state = (state *
 * 1103515245 + 12345) % 2147483648, draw = state /
 * 65536 -- continuing across cases. The first draw
 * of a case sets a base letter, draw % 23, and each
 * letter is then base + draw % 4, so a case uses a
 * four-letter window of the alphabet and its
 * answer, set by the smallest non-'a' letter
 * present, varies from case to case (4 to 25 over
 * these 120 cases) instead of saturating at 25 as a
 * full-alphabet string of this length would. Every
 * case scans all 25000 letters taking the maximum
 * distance to 'a', so no case exits early.
 * Generation is inside the timed region for every
 * implementation. The sink folds each answer as
 * check = (check * 131 + ans) % 1000000007 and
 * prints "120 cases: checksum N". The C mirror
 * scans a byte buffer, since the workload is
 * lowercase ASCII, taking the same maximum
 * distance; the scan itself is the same.
 */

#include <stdio.h>

typedef long long i64;

#define N 25000

static char buf[N];

static i64 min_operations(i64 n) {
    i64 best = 0;
    for (i64 i = 0; i < n; i++) {
        if (buf[i] >= 'a' && buf[i] <= 'z') {
            i64 dist = (26 - (buf[i] - 'a'))
                % 26;
            if (dist > best) best = dist;
        }
    }
    return best;
}

static i64 fold(i64 check, i64 ans) {
    return (check * 131 + ans)
        % 1000000007;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3675;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 base = next_random(&state) % 23;
        for (i64 i = 0; i < N; i++) {
            buf[i] = (char)('a' + base
                + next_random(&state) % 4);
        }
        check = fold(check,
            min_operations(N));
    }
    printf("120 cases: checksum %lld\n",
        check);
    return 0;
}

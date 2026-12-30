/*
 * Bench for LeetCode #3654: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 25000 values
 * drawn from the LCG seeded 3654 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across cases. The first
 * draw of a case sets k = 500 + draw %
 * 1000, so k varies between 500 and
 * 1499 and no implementation can
 * specialize the remainder operation to
 * a constant divisor; each value is
 * then 1 + draw % 1000000, which the
 * draw's range caps at 32768. Answers
 * land in the thousands to tens of
 * thousands: the remainder table is
 * small enough to stay hot, and the
 * work is the per-element remainder and
 * table fall, on top of the same
 * generation loop every implementation
 * runs. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + ans) % 1000000007 and
 * prints "120 cases: checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define N 25000
#define KMAX 1499

static i64 nums[N];
static i64 dp[KMAX];

static i64 min_array_sum(i64 n, i64 k) {
    if (k < 1) return -1;
    for (i64 i = 0; i < k; i++) {
        dp[i] = 400000000000000LL;
    }
    dp[0] = 0;
    i64 cur = 0;
    for (i64 i = 0; i < n; i++) {
        cur += nums[i];
        i64 r = cur % k;
        if (dp[r] < cur) cur = dp[r];
        dp[r] = cur;
    }
    return cur;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3654;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 k = 500 + next_random(&state) % 1000;
        for (i64 i = 0; i < N; i++) {
            nums[i] = 1
                + next_random(&state) % 1000000;
        }
        i64 ans = min_array_sum(N, k);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}

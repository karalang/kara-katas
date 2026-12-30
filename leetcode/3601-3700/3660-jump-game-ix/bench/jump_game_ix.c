/*
 * Bench for LeetCode #3660: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 25000 values
 * drawn from the LCG seeded 3660 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across cases. The first
 * draw of a case picks the shape by
 * its parity, 60 cases each: even,
 * values uniform in 1..1000, where a
 * deep dip bridges nearly everything
 * to near the maximum; odd, values
 * 1 + i + draw % 7, ascending with
 * local dips, where most indices
 * answer near their own value and the
 * prefix maximum rarely exceeds the
 * suffix minimum by much. Either way
 * the whole array is scanned twice --
 * prefix maxima left to right, then
 * the answer right to left against the
 * suffix minimum -- and every answer
 * element is folded into the sink, so
 * no case exits early. Generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer element in order as check =
 * (check * 131 + ans[i]) % 1000000007
 * and prints "120 cases: checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define N 25000

static i64 nums[N];
static i64 pre[N];
static i64 ans[N];

static void jump_game_ix(i64 n) {
    i64 best = nums[0];
    for (i64 i = 0; i < n; i++) {
        if (nums[i] > best) best = nums[i];
        pre[i] = best;
    }
    ans[n - 1] = pre[n - 1];
    i64 suf = nums[n - 1];
    for (i64 i = n - 2; i >= 0; i--) {
        ans[i] = pre[i] > suf ? ans[i + 1]
                              : pre[i];
        if (nums[i] < suf) suf = nums[i];
    }
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3660;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        int ascending =
            next_random(&state) % 2 == 1;
        for (i64 i = 0; i < N; i++) {
            i64 draw = next_random(&state);
            nums[i] = ascending
                ? 1 + i + draw % 7
                : 1 + draw % 1000;
        }
        jump_game_ix(N);
        for (i64 i = 0; i < N; i++) {
            check = (check * 131 + ans[i])
                % 1000000007;
        }
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}

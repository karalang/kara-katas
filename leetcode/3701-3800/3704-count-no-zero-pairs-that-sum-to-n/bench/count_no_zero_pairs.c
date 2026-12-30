/*
 * Bench for LeetCode #3704: the star arm on 200000
 * cases generated in the loop. The LCG seeded 3704
 * -- state = (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536 -- continues
 * across cases, and each case is n =
 * 1000000000000000 - draw, just below the 10^15
 * ceiling (draw is at most 32767). Each case runs
 * the iterative digit DP over carry by alive_a by
 * alive_b, least-significant digit first: an alive
 * summand may put 1..9 and stay alive or (except
 * at position 0) 0 and terminate, a dead summand
 * puts only 0, and choosing da forces db through
 * the column sum; generation is inside the timed
 * region for every implementation. The sink folds
 * each answer with fold(check, ans), where
 * fold(check, v) = (check * 131 + v) % 1000000007
 * -- ans is below 10^15, so the fold is exact in
 * i64 -- and prints "200000 cases: checksum N".
 */

#include <stdio.h>

typedef long long i64;

static i64 count_no_zero_pairs(i64 n) {
    if (n < 2) return 0;
    i64 digits[20];
    i64 len = 0;
    i64 t = n;
    while (t > 0) {
        digits[len++] = t % 10;
        t /= 10;
    }
    /* State index carry * 4 + alive_a * 2
     * + alive_b; both start alive, carry 0. */
    i64 dp[8] = {0, 0, 0, 1, 0, 0, 0, 0};
    for (i64 pos = 0; pos < len; pos++) {
        i64 d = digits[pos];
        i64 next[8] = {0};
        for (i64 carry = 0; carry < 2; carry++) {
            for (i64 alive_a = 0; alive_a < 2;
                    alive_a++) {
                for (i64 alive_b = 0;
                        alive_b < 2; alive_b++) {
                    i64 val = dp[carry * 4
                        + alive_a * 2 + alive_b];
                    if (val == 0) continue;
                    i64 da_lo = (alive_a == 1
                        && pos == 0) ? 1 : 0;
                    i64 da_hi = alive_a == 1
                        ? 10 : 1;
                    for (i64 da = da_lo; da < da_hi;
                            da++) {
                        i64 next_a = da > 0 ? 1 : 0;
                        for (i64 carry_out = 0;
                                carry_out < 2;
                                carry_out++) {
                            i64 db = d
                                + 10 * carry_out
                                - carry - da;
                            if (db < 0 || db > 9)
                                continue;
                            if (alive_b == 0
                                    && db != 0)
                                continue;
                            if (alive_b == 1
                                    && pos == 0
                                    && db == 0)
                                continue;
                            i64 next_b = db > 0
                                ? 1 : 0;
                            next[carry_out * 4
                                + next_a * 2
                                + next_b] += val;
                        }
                    }
                }
            }
        }
        for (i64 i = 0; i < 8; i++)
            dp[i] = next[i];
    }
    return dp[0] + dp[1] + dp[2] + dp[3];
}

int main(void) {
    i64 state = 3704;
    i64 check = 0;
    for (i64 c = 0; c < 200000; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 n = 1000000000000000LL
            - state / 65536;
        i64 ans = count_no_zero_pairs(n);
        check = (check * 131 + ans)
            % 1000000007LL;
    }
    printf("200000 cases: checksum %lld\n",
        check);
    return 0;
}

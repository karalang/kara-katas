/*
 * Bench for LeetCode #3708: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3708 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state / 65536
 * -- continues across cases, and each case
 * builds an array of length 500 planting
 * Fibonacci extensions: at each position
 * i >= 2, if draw % 3 == 0 and the sum of
 * the previous two is at most 10^9, that sum
 * is stored, otherwise a fresh value
 * 1 + (draw / 3) % 6 in 1..6 is stored, so
 * values stay within the constraints and
 * answers run from 5 to 16. Each case runs
 * the star arm: one scan keeping the current
 * run length, extending on a matching triple
 * and resetting to 2 otherwise; generation
 * is inside the timed region for every
 * implementation. The sink folds each answer
 * with fold(check, ans), where fold(check,
 * v) = (check * 131 + v) % 1000000007, and
 * prints "20000 cases: checksum N".
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define N 500

static i64 nums[N];

static i64 longest_fibonacci_subarray(i64 n) {
    if (n < 2) return n;
    i64 cur = 2;
    i64 best = 2;
    for (i64 i = 2; i < n; i++) {
        if (nums[i] == nums[i - 1]
                + nums[i - 2]) {
            cur += 1;
        } else {
            cur = 2;
        }
        if (cur > best) best = cur;
    }
    return best;
}

int main(void) {
    i64 state = 3708;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            i64 draw = state / 65536;
            if (i >= 2 && draw % 3 == 0
                    && nums[i - 1] + nums[i - 2]
                        <= 1000000000LL) {
                nums[i] = nums[i - 1]
                    + nums[i - 2];
            } else {
                nums[i] = 1 + (draw / 3) % 6;
            }
        }
        i64 ans = longest_fibonacci_subarray(N);
        check = (check * 131 + ans) % MOD;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

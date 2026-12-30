/*
 * Bench for LeetCode #3701: the star arm on
 * 5000 cases generated in the loop. The LCG
 * seeded 3701 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case is
 * 1000 values, each draw % 100 + 1, so uniform
 * in 1..100; generation is inside the timed
 * region for every implementation. Each case
 * runs the star arm: enumerate pairs each
 * value with its index, map signs it by the
 * index's parity, and sum folds the signed
 * values. The sink folds each answer with
 * fold(check, ans + 100000), where fold(check,
 * v) = (check * 131 + v) % 1000000007 -- the
 * shift keeps every folded value positive,
 * since no answer here is below -50000 -- and
 * prints "5000 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL

static i64 nums[1000];

static i64 alternating_sum(const i64 *values, i64 n) {
    i64 total = 0;
    for (i64 i = 0; i < n; i++)
        total += (i % 2 == 0) ? values[i] : -values[i];
    return total;
}

int main(void) {
    i64 state = 3701;
    i64 check = 0;
    for (i64 c = 0; c < 5000; c++) {
        for (i64 i = 0; i < 1000; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            nums[i] = (state / 65536) % 100 + 1;
        }
        i64 ans = alternating_sum(nums, 1000);
        check = (check * 131 + ans + 100000) % MOD;
    }
    printf("5000 cases: checksum %lld\n", check);
    return 0;
}

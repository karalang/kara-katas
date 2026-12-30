/*
 * Bench for LeetCode #3686: the star arm on
 * 200 cases generated in the loop. The LCG
 * seeded 3686 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 5000 elements, each
 * element state % 100000 + 1 after one LCG
 * step, so values span the full 1..100000
 * constraint range with both parities common.
 * Each case counts its stable subsequences by
 * the four-state DP over last parity and
 * trailing run length, and every answer x
 * folds into the sink as check = (check * 131
 * + x) % 1000000007. Generation is inside the
 * timed region for every implementation.
 * Prints "200 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

static i64 stable_subsequences(
        const i64 *nums, i64 n) {
    i64 odd1 = 0, odd2 = 0;
    i64 even1 = 0, even2 = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] % 2 == 1) {
            i64 add1 = (1 + even1 + even2)
                % 1000000007;
            i64 add2 = odd1;
            odd1 = (odd1 + add1) % 1000000007;
            odd2 = (odd2 + add2) % 1000000007;
        } else {
            i64 add1 = (1 + odd1 + odd2)
                % 1000000007;
            i64 add2 = even1;
            even1 = (even1 + add1)
                % 1000000007;
            even2 = (even2 + add2)
                % 1000000007;
        }
    }
    return (odd1 + odd2 + even1 + even2)
        % 1000000007;
}

int main(void) {
    i64 state = 3686;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        i64 nums[5000];
        for (i64 i = 0; i < 5000; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 100000 + 1;
        }
        check = (check * 131
            + stable_subsequences(nums, 5000))
            % 1000000007;
    }
    printf("200 cases: checksum %lld\n",
        check);
    return 0;
}

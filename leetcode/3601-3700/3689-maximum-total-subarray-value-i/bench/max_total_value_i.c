/*
 * Bench for LeetCode #3689: the star arm on
 * 500 cases generated in the loop. The LCG
 * seeded 3689 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 5000 elements, each
 * element state % 1000000001 after one LCG
 * step, so values span 0..1000000000; one
 * further LCG step gives k = 1 + state %
 * 100000, spanning 1..100000. Each case
 * answers k * (max - min) and the answer x
 * folds into the sink as check = (check * 131 +
 * x) % 1000000007. Generation is inside the
 * timed region for every implementation. Prints
 * "500 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

int main(void) {
    i64 state = 3689;
    i64 check = 0;
    for (i64 c = 0; c < 500; c++) {
        i64 nums[5000];
        for (i64 i = 0; i < 5000; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 1000000001;
        }
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 k = 1 + state % 100000;
        i64 lo = nums[0];
        i64 hi = nums[0];
        for (i64 i = 0; i < 5000; i++) {
            if (nums[i] < lo)
                lo = nums[i];
            if (nums[i] > hi)
                hi = nums[i];
        }
        i64 ans = k * (hi - lo);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("500 cases: checksum %lld\n",
        check);
    return 0;
}

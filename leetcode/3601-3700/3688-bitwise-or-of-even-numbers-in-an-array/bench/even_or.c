/*
 * Bench for LeetCode #3688: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3688 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 100 elements (the
 * constraint ceiling), each element state % 100
 * + 1 after one LCG step, so values span 1..100.
 * Each case ORs its even elements together and
 * the answer x folds into the sink as check =
 * (check * 131 + x) % 1000000007. Generation is
 * inside the timed region for every
 * implementation. Prints "20000 cases: checksum
 * N".
 *
 */

#include <stdio.h>

typedef long long i64;

int main(void) {
    i64 state = 3688;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        i64 nums[100];
        for (i64 i = 0; i < 100; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 100 + 1;
        }
        i64 ans = 0;
        for (i64 i = 0; i < 100; i++) {
            if (nums[i] % 2 == 0)
                ans |= nums[i];
        }
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

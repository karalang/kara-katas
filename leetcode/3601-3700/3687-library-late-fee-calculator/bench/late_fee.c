/*
 * Bench for LeetCode #3687: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3687 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 100 elements, each
 * element state % 30 + 1 after one LCG step, so
 * values span 1..30 and every fee tier is hit
 * often. Each case's total late fee -- 1 for a
 * 1-day book, 2 per day for 2..5 days, 3 per
 * day above 5 -- folds into the sink as check =
 * (check * 131 + total) % 1000000007.
 * Generation is inside the timed region for
 * every implementation. Prints "20000 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

int main(void) {
    i64 state = 3687;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        i64 days[100];
        for (i64 i = 0; i < 100; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            days[i] = state % 30 + 1;
        }
        i64 total = 0;
        for (i64 i = 0; i < 100; i++) {
            i64 d = days[i];
            if (d == 1) {
                total += 1;
            } else if (d >= 2 && d <= 5) {
                total += 2 * d;
            } else if (d > 5) {
                total += 3 * d;
            }
        }
        check = (check * 131 + total)
            % 1000000007;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

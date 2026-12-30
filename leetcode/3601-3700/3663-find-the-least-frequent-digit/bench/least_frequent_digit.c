/*
 * Bench for LeetCode #3663: the star
 * arm on 300000 cases generated in the
 * loop. The LCG seeded 3663 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648 -- continues across cases,
 * and each case takes n = 1 + state %
 * 2147483647, so nearly every case is a
 * full ten digits spread over the whole
 * constraint range and every digit is
 * peeled and counted before the ten
 * slots are scanned; no case exits
 * early. The work is the per-digit
 * peel, the fixed ten-slot frequency
 * count and the answer scan, on top of
 * the same generation step every
 * implementation runs. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer digit as check = (check * 131
 * + answer) % 1000000007 and prints
 * "300000 cases: checksum N".
 *
 * The C mirror counts in a fixed array
 * of ten slots on the stack, where the
 * other mirrors allocate their table;
 * the counting itself is the same.
 */

#include <stdio.h>

typedef long long i64;

static i64 least_frequent_digit(i64 n) {
    if (n == 0) return 0;
    i64 counts[10] = {0};
    i64 x = n < 0 ? -n : n;
    while (x > 0) {
        counts[x % 10] += 1;
        x /= 10;
    }
    i64 best = 0;
    i64 best_count = 11;
    for (i64 d = 0; d < 10; d++) {
        if (counts[d] > 0
                && counts[d] < best_count) {
            best = d;
            best_count = counts[d];
        }
    }
    return best;
}

int main(void) {
    i64 state = 3663;
    i64 check = 0;
    for (i64 c = 0; c < 300000; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 n = 1 + state % 2147483647;
        i64 ans = least_frequent_digit(n);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("300000 cases: checksum %lld\n",
        check);
    return 0;
}

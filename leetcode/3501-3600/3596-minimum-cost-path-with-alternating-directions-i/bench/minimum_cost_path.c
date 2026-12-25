/*
 * Bench for LeetCode #3596: the star arm on
 * 2000000 cases generated in the loop. Each
 * case draws m and n uniform in 1..1000000
 * (the constraint ceiling) from the LCG
 * seeded 3596 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state /
 * 65536 -- and every 1000th case is then
 * overwritten with a reachable size, cycling
 * (1, 1), (2, 1), (1, 2) by c % 1000, so the
 * reachable answers recur among the
 * unreachable ceiling-sized ones. Generation
 * is inside the timed region for every
 * implementation; the arm itself is O(1), so
 * the loop and the LCG dominate. The sink
 * folds every answer as check = (check * 131
 * + ans + 2) % 1000000007 and prints
 * "2000000 cases: checksum N".
 */

#include <stdio.h>

typedef long long i64;

static i64 min_cost(i64 m, i64 n) {
    if (m < 1 || n < 1) return -1;
    i64 s = m + n - 2;
    if (s == 0) return 1;
    if (s == 1) return 1 + m * n;
    return -1;
}

int main(void) {
    i64 state = 3596;
    i64 check = 0;
    for (i64 c = 0; c < 2000000; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 m = 1 + (state / 65536) % 1000000;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 n = 1 + (state / 65536) % 1000000;
        if (c % 1000 == 0) {
            m = 1;
            n = 1;
        } else if (c % 1000 == 1) {
            m = 2;
            n = 1;
        } else if (c % 1000 == 2) {
            m = 1;
            n = 2;
        }
        i64 ans = min_cost(m, n);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("2000000 cases: checksum %lld\n",
           check);
    return 0;
}

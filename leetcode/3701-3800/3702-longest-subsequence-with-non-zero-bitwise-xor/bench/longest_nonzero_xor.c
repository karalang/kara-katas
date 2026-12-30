/*
 * Bench for LeetCode #3702: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3702 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state / 65536
 * -- continues across cases, and each case
 * builds an array of length 1000 with values
 * draw * 30000 (below the 10^9 ceiling, since
 * draw < 32768). Each case runs the star arm:
 * fold the array to its total XOR, test for
 * any non-zero element, answer 1000, 999 or
 * 0; generation is inside the timed region
 * for every implementation. The sink folds
 * each answer with fold(check, ans), where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "20000 cases:
 * checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define N 1000

static i64 nums[N];

static i64 longest_subsequence(i64 n) {
    i64 total = 0;
    i64 any_nonzero = 0;
    for (i64 i = 0; i < n; i++) {
        total ^= nums[i];
        if (nums[i] != 0) any_nonzero = 1;
    }
    if (total != 0) return n;
    if (any_nonzero) return n - 1;
    return 0;
}

int main(void) {
    i64 state = 3702;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            nums[i] = (state / 65536) * 30000;
        }
        i64 ans = longest_subsequence(N);
        check = (check * 131 + ans) % MOD;
    }
    printf("20000 cases: checksum %lld\n", check);
    return 0;
}

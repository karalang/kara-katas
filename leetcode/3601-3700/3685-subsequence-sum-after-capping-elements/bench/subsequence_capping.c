/*
 * Bench for LeetCode #3685: the star arm on
 * 64 cases generated in the loop. The LCG
 * seeded 3685 -- state = (state * 1103515245
 * + 12345) % 2147483648 -- continues across
 * cases, and each case is 200 elements, each
 * element state % 200 + 1 after one LCG step,
 * so values span 1..200. Each case answers
 * all 200 caps for k = 500 by sorting once
 * and sweeping the cap upward with an
 * incremental subset-sum table over the
 * elements below the cap plus a residue check
 * over the capped count, and every output
 * entry folds into the sink as 1 for true and
 * 0 for false, check = (check * 131 + x) %
 * 1000000007. Generation is inside the timed
 * region for every implementation. Prints "64
 * cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

static int cmp_i64(const void *pa,
        const void *pb) {
    i64 a = *(const i64 *)pa;
    i64 b = *(const i64 *)pb;
    if (a != b) return a < b ? -1 : 1;
    return 0;
}

int main(void) {
    i64 state = 3685;
    i64 check = 0;
    for (i64 c = 0; c < 64; c++) {
        i64 vals[200];
        for (i64 i = 0; i < 200; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            vals[i] = state % 200 + 1;
        }
        qsort(vals, 200, sizeof(i64),
            cmp_i64);
        char dp[501];
        memset(dp, 0, sizeof(dp));
        dp[0] = 1;
        i64 p = 0;
        for (i64 x = 1; x <= 200; x++) {
            while (p < 200 && vals[p] < x) {
                i64 v = vals[p];
                if (v >= 1 && v <= 500) {
                    for (i64 s = 500; s >= v;
                            s--) {
                        if (dp[s - v])
                            dp[s] = 1;
                    }
                }
                p++;
            }
            i64 capped = 200 - p;
            int ans = 0;
            for (i64 t = 0;
                    t <= capped
                        && t * x <= 500;
                    t++) {
                if (dp[500 - t * x])
                    ans = 1;
            }
            check = (check * 131 + ans)
                % 1000000007;
        }
    }
    printf("64 cases: checksum %lld\n",
        check);
    return 0;
}

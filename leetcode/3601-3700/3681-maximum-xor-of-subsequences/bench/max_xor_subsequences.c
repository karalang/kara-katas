/*
 * Bench for LeetCode #3681: the star arm on
 * 20 cases generated in the loop. Each case
 * is 100000 elements -- the length ceiling
 * -- drawn by the LCG seeded 3681, state =
 * (state * 1103515245 + 12345) % 2147483648,
 * continuing across cases, one step per
 * element giving value ((state / 65536) *
 * 1103515245) % 1000000001, so values span
 * the full range up to the 10^9 ceiling.
 * Each case runs the full star arm, the
 * leading-bit basis insertion and the
 * descending greedy pass; with 100000
 * full-range values the basis saturates at
 * full rank and every case answers
 * 1073741823 = 2^30 - 1, so the timed work
 * is the insertion throughput at the
 * ceiling. Generation is inside the timed
 * region for every implementation. The sink
 * folds every answer as check = (check *
 * 131 + ans) % 1000000007 and prints "20
 * cases: checksum N". The elements live in
 * a flat static array where the other
 * mirrors allocate a vector per case.
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

#define MOD 1000000007LL
#define MAXN 100000

static i64 nums[MAXN];

static i64 max_xor_subsequences(i64 n) {
    i64 basis[31] = {0};
    for (i64 i = 0; i < n; i++) {
        i64 x = nums[i];
        while (x > 0) {
            int b = 63
                - __builtin_clzll(
                      (unsigned long long)x);
            if (basis[b] == 0) {
                basis[b] = x;
                break;
            }
            x ^= basis[b];
        }
    }
    i64 ans = 0;
    for (int b = 30; b >= 0; b--) {
        i64 cand = ans ^ basis[b];
        if (cand > ans) {
            ans = cand;
        }
    }
    return ans;
}

int main(void) {
    i64 state = 3681;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245LL
                + 12345) % 2147483648LL;
            nums[i] = ((state / 65536)
                * 1103515245LL) % 1000000001LL;
        }
        i64 ans = max_xor_subsequences(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

/*
 * Bench for LeetCode #3599: the star arm on
 * 8 cases generated in the loop. Each case
 * is an array of n = 250 (the constraint
 * ceiling) partitioned into k = 75 parts,
 * values uniform in 1..1000000000 from the
 * LCG seeded 3599 -- state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536 -- two draws combined as
 * 1 + (d1 * 32768 + d2) % 1000000000 so the
 * values reach the ceiling range a single
 * 15-bit draw cannot. Generation is inside
 * the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + ans + 2)
 * % 1000000007 and prints "8 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

static i64 min_xor(const i64 *nums, i64 n,
                   i64 k) {
    if (k < 1 || k > n) return -1;
    i64 pref[251];
    i64 prev[251];
    i64 cur[251];
    pref[0] = 0;
    for (i64 i = 0; i < n; i++) {
        pref[i + 1] = pref[i] ^ nums[i];
    }
    const i64 inf = 2000000000;
    for (i64 i = 0; i <= n; i++) prev[i] = inf;
    prev[0] = 0;
    for (i64 part = 1; part <= k; part++) {
        for (i64 i = 0; i <= n; i++) cur[i] = inf;
        for (i64 i = part; i <= n; i++) {
            i64 best = inf;
            for (i64 j = part - 1; j < i; j++) {
                i64 seg = pref[i] ^ pref[j];
                i64 cand =
                    prev[j] > seg ? prev[j] : seg;
                if (cand < best) best = cand;
            }
            cur[i] = best;
        }
        for (i64 i = 0; i <= n; i++) {
            prev[i] = cur[i];
        }
    }
    return prev[n];
}

int main(void) {
    i64 state = 3599;
    i64 check = 0;
    for (i64 c = 0; c < 8; c++) {
        i64 nums[250];
        for (i64 i = 0; i < 250; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            i64 d1 = state / 65536;
            state = (state * 1103515245 + 12345)
                % 2147483648;
            i64 d2 = state / 65536;
            nums[i] =
                1 + (d1 * 32768 + d2) % 1000000000;
        }
        i64 ans = min_xor(nums, 250, 75);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("8 cases: checksum %lld\n", check);
    return 0;
}

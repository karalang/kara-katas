/*
 * Bench for LeetCode #3670: the star arm on
 * 200 cases generated in the loop. The LCG
 * seeded 3670 -- state = (state * 1103515245
 * + 12345) % 2147483648 -- continues across
 * cases, and each case is 10000 elements,
 * each element state % 4095 + 1 after one
 * LCG step, so values span 1..4095 and the
 * SOS table is 4096 wide: about 25000 DP
 * steps against 10000 seeded and queried
 * elements per case. Each answer folds into
 * the sink as check = (check * 131 + ans) %
 * 1000000007. Generation is inside the timed
 * region for every implementation. Prints
 * "200 cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

static i64 max_product_no_common_bits(
        const i64 *nums, i64 n) {
    i64 max_val = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] > max_val) {
            max_val = nums[i];
        }
    }
    i64 width = 0;
    i64 rest = max_val;
    while (rest > 0) {
        width++;
        rest >>= 1;
    }
    i64 size = 1LL << width;
    static i64 dp[4096];
    for (i64 mask = 0; mask < size; mask++) {
        dp[mask] = 0;
    }
    for (i64 i = 0; i < n; i++) {
        dp[nums[i]] = nums[i];
    }
    for (i64 bit = 0; bit < width; bit++) {
        i64 step = 1LL << bit;
        for (i64 base = 0; base < size;
                base += 2 * step) {
            for (i64 mask = base + step;
                    mask < base + 2 * step;
                    mask++) {
                if (dp[mask - step]
                        > dp[mask]) {
                    dp[mask] = dp[mask - step];
                }
            }
        }
    }
    i64 full = size - 1;
    i64 best = 0;
    for (i64 i = 0; i < n; i++) {
        i64 cand = nums[i]
            * dp[full ^ nums[i]];
        if (cand > best) {
            best = cand;
        }
    }
    return best;
}

int main(void) {
    i64 state = 3670;
    i64 check = 0;
    static i64 nums[10000];
    for (i64 c = 0; c < 200; c++) {
        for (i64 i = 0; i < 10000; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 4095 + 1;
        }
        i64 ans = max_product_no_common_bits(
            nums, 10000);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("200 cases: checksum %lld\n",
        check);
    return 0;
}

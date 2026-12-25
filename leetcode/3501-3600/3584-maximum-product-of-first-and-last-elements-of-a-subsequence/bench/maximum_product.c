/*
 * Bench for LeetCode #3584: the star arm on 20
 * cases of n = 100000 (the constraint ceiling),
 * generated in the loop from the LCG (seed
 * 3584, continuing across cases): each value is
 * draw % 2001 - 1000, so values lie in
 * -1000..1000 with both signs dense, and m
 * spreads deterministically over the cases as
 * 2 + (case * 4999) % 99999, so the eligible-
 * prefix boundary lands at a different depth
 * each case. Generation is inside the timed
 * region for every implementation. Answers can
 * be negative, so the sink folds every answer
 * as check = (check * 131 + ((got % 1000000007)
 * + 1000000007) % 1000000007) % 1000000007 and
 * prints "20 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 maximum_product(const i64 *nums, i64 n, i64 m) {
    if (m == 1) {
        i64 ans = 0;
        for (i64 i = 0; i < n; i++) {
            i64 sq = nums[i] * nums[i];
            if (sq > ans) ans = sq;
        }
        return ans;
    }
    i64 pre_min = nums[0];
    i64 pre_max = nums[0];
    i64 ans = -(1LL << 62);
    for (i64 j = m - 1; j < n; j++) {
        if (j > m - 1) {
            i64 x = nums[j - m + 1];
            if (x < pre_min) pre_min = x;
            if (x > pre_max) pre_max = x;
        }
        i64 cand = nums[j] >= 0 ? pre_max * nums[j]
                                : pre_min * nums[j];
        if (cand > ans) ans = cand;
    }
    return ans;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3584;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 100000);
    for (i64 c = 0; c < 20; c++) {
        i64 m = 2 + (c * 4999) % 99999;
        for (i64 i = 0; i < 100000; i++) {
            nums[i] = next_random(&seed) % 2001 - 1000;
        }
        i64 got = maximum_product(nums, 100000, m);
        check = (check * 131
            + ((got % 1000000007) + 1000000007)
                % 1000000007)
            % 1000000007;
    }
    free(nums);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}

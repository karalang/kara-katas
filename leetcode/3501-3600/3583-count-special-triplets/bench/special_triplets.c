/*
 * Bench for LeetCode #3583: the star arm on 20
 * cases of n = 100000 (the constraint ceiling),
 * generated in the loop from the LCG (seed
 * 3583, continuing across cases): each value is
 * draw % 16, so values lie in 0..15 and doubled
 * outer values occur constantly. Generation is
 * inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + got % 1000000007) %
 * 1000000007 and prints "20 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 special_triplets(const i64 *nums, i64 n) {
    i64 mx = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] > mx) {
            mx = nums[i];
        }
    }
    i64 *left = calloc((size_t)(mx + 1), sizeof(i64));
    i64 *right = calloc((size_t)(mx + 1), sizeof(i64));
    for (i64 i = 0; i < n; i++) {
        right[nums[i]] += 1;
    }
    i64 ans = 0;
    for (i64 j = 0; j < n; j++) {
        i64 x = nums[j];
        right[x] -= 1;
        if (2 * x <= mx) {
            ans = (ans + left[2 * x] * right[2 * x])
                % 1000000007;
        }
        left[x] += 1;
    }
    free(left);
    free(right);
    return ans;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3583;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 100000);
    for (int c = 0; c < 20; c++) {
        for (i64 i = 0; i < 100000; i++) {
            nums[i] = next_random(&seed) % 16;
        }
        i64 got = special_triplets(nums, 100000);
        check = (check * 131 + got % 1000000007)
            % 1000000007;
    }
    free(nums);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}

/*
 * Bench for LeetCode #3644: the star arm on
 * 20 queries, each at the constraint ceiling
 * of n = 100000, generated in the loop from
 * the LCG seeded 3644 -- state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536 -- continuing across queries.
 * Each query first draws an aligned segment
 * start lo = (draw % 12) * 8192, fills the
 * identity permutation 0..99999, then
 * Fisher-Yates shuffles only the segment
 * lo..lo + 8191 (for i from 8191 down to 1,
 * swap position lo + i with lo + j for j
 * uniform in 0..i), so the permutation is
 * sorted outside one aligned 8192 block and
 * the misplaced values all share the block's
 * high bits: the answer is lo itself on
 * every query here, varying from 0 to 90112,
 * rather than the 0 a full shuffle of
 * 0..99999 would almost surely give. The
 * star arm still scans all 100000 positions
 * and folds roughly 8192 misplaced values
 * per query. Generation is inside the timed
 * region for every implementation. The sink
 * folds every answer as check = (check * 131
 * + ans) % 1000000007 and prints "20 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static i64 sort_permutation(const i64 *nums,
        i64 n) {
    i64 ans = 0;
    int found = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] != i) {
            if (found) {
                ans &= nums[i];
            } else {
                ans = nums[i];
                found = 1;
            }
        }
    }
    return found ? ans : 0;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *nums = malloc(100000 * sizeof(i64));
    i64 state = 3644;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        i64 lo = (next_random(&state) % 12)
            * 8192;
        for (i64 i = 0; i < 100000; i++) {
            nums[i] = i;
        }
        for (i64 i = 8191; i > 0; i--) {
            i64 j = next_random(&state)
                % (i + 1);
            i64 tmp = nums[lo + i];
            nums[lo + i] = nums[lo + j];
            nums[lo + j] = tmp;
        }
        i64 got = sort_permutation(nums,
            100000);
        check = (check * 131 + got)
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    return 0;
}

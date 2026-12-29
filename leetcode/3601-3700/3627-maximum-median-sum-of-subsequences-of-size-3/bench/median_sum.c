/*
 * Bench for LeetCode #3627: the star
 * arm on 20 queries, each 300000 values
 * generated in the loop from the LCG
 * seeded 3627 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each value is 1 +
 * (draw * 1000003) % 1000000000, one
 * draw per value, spreading values over
 * 1..10^9. Generation is inside the
 * timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + got)
 * % 1000000007 and prints "20 cases:
 * checksum N".
 *
 * C has no growable vector, so the
 * values and the sorted copy live in
 * two flat buffers reused across
 * queries; the copy, qsort and strided
 * sum are the star arm's.
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

static int cmp_i64(const void *a,
        const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    if (x < y) {
        return -1;
    }
    if (x > y) {
        return 1;
    }
    return 0;
}

static i64 median_sum(const i64 *nums, i64 n,
        i64 *sorted) {
    if (n % 3 != 0) {
        return 0;
    }
    memcpy(sorted, nums,
        (size_t)n * sizeof(i64));
    qsort(sorted, (size_t)n, sizeof(i64),
        cmp_i64);
    i64 ans = 0;
    for (i64 i = n / 3; i < n; i += 2) {
        ans += sorted[i];
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *nums =
        malloc(300000 * sizeof(i64));
    i64 *sorted =
        malloc(300000 * sizeof(i64));
    i64 state = 3627;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        for (i64 i = 0; i < 300000; i++) {
            i64 r = next_random(&state);
            nums[i] = 1
                + (r * 1000003LL)
                    % 1000000000LL;
        }
        check = (check * 131
            + median_sum(nums, 300000,
                sorted)) % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(nums);
    free(sorted);
    return 0;
}

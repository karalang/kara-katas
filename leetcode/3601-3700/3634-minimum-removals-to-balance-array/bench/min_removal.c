/*
 * Bench for LeetCode #3634: the star
 * arm on 10 queries, each at the
 * constraint ceiling of n = 100000
 * values, generated in the loop from
 * the LCG seeded 3634 -- state = (state
 * * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each query draws k =
 * 1 + draw % 10 first, then the 100000
 * values, each from two draws as 1 +
 * (hi * 32768 + lo) % 1000000000, so
 * values spread over the whole
 * 1..1000000000 constraint range.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer as check = (check
 * * 131 + got) % 1000000007 and prints
 * "10 cases: checksum N".
 *
 *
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

static i64 min_removal(const i64 *nums,
        i64 n, i64 k, i64 *sorted) {
    if (n == 0) {
        return 0;
    }
    memcpy(sorted, nums,
        (size_t)n * sizeof(i64));
    qsort(sorted, (size_t)n, sizeof(i64),
        cmp_i64);
    i64 best = 0;
    i64 j = 0;
    for (i64 i = 0; i < n; i++) {
        if (j < i) {
            j = i;
        }
        while (j < n
                && sorted[j] <= k * sorted[i]) {
            j++;
        }
        if (j - i > best) {
            best = j - i;
        }
    }
    return n - best;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    static i64 nums[100000];
    static i64 sorted[100000];
    i64 state = 3634;
    i64 check = 0;
    for (int q = 0; q < 10; q++) {
        i64 k = 1 + next_random(&state) % 10;
        for (int i = 0; i < 100000; i++) {
            i64 hi = next_random(&state);
            i64 lo = next_random(&state);
            nums[i] = 1 + (hi * 32768 + lo)
                % 1000000000LL;
        }
        check = (check * 131
            + min_removal(nums, 100000, k,
                sorted)) % 1000000007LL;
    }
    printf("10 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

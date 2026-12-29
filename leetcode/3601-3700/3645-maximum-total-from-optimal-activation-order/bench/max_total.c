/*
 * Bench for LeetCode #3645: the star arm on
 * 20 queries, each at the constraint ceiling
 * of n = 100000, generated in the loop from
 * the LCG seeded 3645 -- state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536 -- continuing across queries.
 * Each element draws a value uniform in
 * 1..100000 and then a limit uniform in
 * 1..100, inside the constraint range, so
 * each of the 100 limit groups holds about
 * 1000 values and sorting every bucket
 * descending to take its top L does real
 * work on every query. Generation is inside
 * the timed region for every implementation.
 * The sink folds every answer as check =
 * (check * 131 + ans) % 1000000007 and prints
 * "20 cases: checksum N".
 *
 * C has no growable vector of vectors, so
 * the buckets are fixed arrays sized by the
 * workload (limits are at most 100 here, and
 * a group can hold at most all 100000
 * values); the grouping, descending sort and
 * top-L sum are the star arm's.
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

#define MAX_LIMIT 100
#define MAX_N 100000

static i64 buckets[MAX_LIMIT + 1][MAX_N];
static i64 bucket_len[MAX_LIMIT + 1];

static int cmp_desc(const void *a, const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    if (x < y) {
        return 1;
    }
    if (x > y) {
        return -1;
    }
    return 0;
}

static i64 max_total(const i64 *value,
        const i64 *limit, i64 n) {
    memset(bucket_len, 0, sizeof(bucket_len));
    i64 max_limit = 0;
    for (i64 i = 0; i < n; i++) {
        if (limit[i] > max_limit) {
            max_limit = limit[i];
        }
    }
    for (i64 i = 0; i < n; i++) {
        if (limit[i] >= 1) {
            buckets[limit[i]][bucket_len[limit[i]]++]
                = value[i];
        }
    }
    i64 ans = 0;
    for (i64 l = 1; l <= max_limit; l++) {
        qsort(buckets[l], (size_t)bucket_len[l],
            sizeof(i64), cmp_desc);
        i64 take = l < bucket_len[l]
            ? l : bucket_len[l];
        for (i64 i = 0; i < take; i++) {
            ans += buckets[l][i];
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *value = malloc(MAX_N * sizeof(i64));
    i64 *limit = malloc(MAX_N * sizeof(i64));
    i64 state = 3645;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        for (i64 i = 0; i < MAX_N; i++) {
            value[i] =
                1 + next_random(&state) % 100000;
            limit[i] =
                1 + next_random(&state) % 100;
        }
        i64 got = max_total(value, limit, MAX_N);
        check = (check * 131 + got)
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(value);
    free(limit);
    return 0;
}

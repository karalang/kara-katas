// LeetCode #2602: Minimum Operations to Make All Array Elements Equal --
// the ★ arm in C, benched: the same sort (qsort), prefix sums and binary
// search, and the same workload as equal.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void min_operations(const int64_t *nums, int64_t n, const int64_t *queries, int64_t m, int64_t *answers) {
    int64_t *sorted = malloc(n * sizeof *sorted);
    memcpy(sorted, nums, n * sizeof *sorted);
    qsort(sorted, n, sizeof *sorted, cmp);
    int64_t *prefix = malloc((n + 1) * sizeof *prefix);
    prefix[0] = 0;
    for (int64_t i = 0; i < n; i++) prefix[i + 1] = prefix[i] + sorted[i];
    for (int64_t j = 0; j < m; j++) {
        int64_t q = queries[j], lo = 0, hi = n;
        while (lo < hi) {
            int64_t mid = lo + (hi - lo) / 2;
            if (sorted[mid] < q) lo = mid + 1; else hi = mid;
        }
        int64_t k = lo;
        answers[j] = (k * q - prefix[k]) + ((prefix[n] - prefix[k]) - (n - k) * q);
    }
    free(sorted);
    free(prefix);
}

static int64_t seed = 2602;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    static int64_t nums[100000];
    int64_t queries[1000], answers[1000];
    for (int i = 0; i < 100000; i++) nums[i] = wide() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int j = 0; j < 10; j++) {
            int64_t i = wide() % 100000;
            nums[i] = wide() % 1000000000 + 1;
        }
        for (int j = 0; j < 1000; j++) queries[j] = wide() % 1000000000 + 1;
        min_operations(nums, 100000, queries, 1000, answers);
        for (int j = 0; j < 1000; j++) check = (check * 31 + answers[j] % 1000000007 + pass) % 1000000007;
    }
    printf("200 passes over 100000 numbers, 1000 queries each: checksum %lld\n", (long long)check);
    return 0;
}

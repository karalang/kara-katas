// LeetCode #3281 -- the bench, in C, the same as score.kara: binary
// search on the score, each gap checked by the greedy that puts each
// number as low as it may among the sorted starts. The copy is sorted
// with qsort.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int compare(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int fits(const int64_t *start, int n, int64_t d, int64_t gap) {
    int64_t last = start[0];
    for (int i = 1; i < n; i++) {
        int64_t here = last + gap > start[i] ? last + gap : start[i];
        if (here > start[i] + d) return 0;
        last = here;
    }
    return 1;
}

static int64_t max_possible_score(const int64_t *start, int n, int64_t d) {
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    memcpy(sorted, start, sizeof(int64_t) * n);
    qsort(sorted, n, sizeof(int64_t), compare);
    int64_t low = 0, high = (sorted[n - 1] + d - sorted[0]) / (n - 1);
    while (low < high) {
        int64_t middle = (low + high + 1) / 2;
        if (fits(sorted, n, d, middle)) low = middle;
        else high = middle - 1;
    }
    free(sorted);
    return low;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 20 arrays of 100000 starts below 2^30, the constraints' most, each
    // with a d below 2^30, all drawn before any is answered
    int64_t seed = 3281;
    static int64_t starts[20][100000];
    int64_t ds[20];
    for (int r = 0; r < 20; r++) {
        for (int i = 0; i < 100000; i++) {
            int64_t hi = next_random(&seed);
            starts[r][i] = hi * 32768 + next_random(&seed);
        }
        int64_t hi = next_random(&seed);
        ds[r] = hi * 32768 + next_random(&seed);
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 20; r++) {
        int64_t score = max_possible_score(starts[r], 100000, ds[r]);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    printf("20 arrays of 100000 starts: score sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

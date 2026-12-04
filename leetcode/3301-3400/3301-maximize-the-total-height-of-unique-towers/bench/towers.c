// LeetCode #3301 -- the bench, in C, the same as towers.kara: the limits
// sorted from the top, each tower taking its own limit or one less than
// the tower before it, whichever is lower, and -1 once a tower has no
// height left.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int rising(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t maximum_total_sum(const int64_t *maximum_height, int64_t n) {
    int64_t *heights = malloc(n * sizeof(int64_t));
    memcpy(heights, maximum_height, n * sizeof(int64_t));
    qsort(heights, n, sizeof(int64_t), rising);
    for (int64_t i = 0, j = n - 1; i < j; i++, j--) {
        int64_t t = heights[i];
        heights[i] = heights[j];
        heights[j] = t;
    }
    int64_t total = 0;
    int64_t cap = INT64_MAX;
    for (int64_t i = 0; i < n; i++) {
        cap = cap - 1 < heights[i] ? cap - 1 : heights[i];
        if (cap <= 0) {
            free(heights);
            return -1;
        }
        total += cap;
    }
    free(heights);
    return total;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 60 arrays of 100000 limits, the constraints' most, from 1 to 10^9,
    // all drawn before any is answered
    seed = 3301;
    int64_t *cases[60];
    for (int c = 0; c < 60; c++) {
        cases[c] = malloc(100000 * sizeof(int64_t));
        for (int i = 0; i < 100000; i++) {
            int64_t high = next_random();
            cases[c][i] = 1 + (high * 32768 + next_random()) % 1000000000;
        }
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 60; c++) {
        int64_t best = maximum_total_sum(cases[c], 100000);
        total += best;
        check = (check * 31 + best + 1) % 1000000007;
    }
    printf("60 arrays of 100000 towers: best sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int c = 0; c < 60; c++) {
        free(cases[c]);
    }
    return 0;
}

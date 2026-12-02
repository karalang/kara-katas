// LeetCode #1984 bench: ten arrays of 1000 scores from 0 to 10^5 drawn
// once; then 20000 calls of the ★ arm, each on the array and with the k
// the checksum so far picks.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t minimum_difference(const int64_t *nums, int64_t n, int64_t k) {
    // the scores sorted; the k closest scores are then some run of k in a
    // row, and the run's spread is its last less its first, so the least
    // over every start
    int64_t *sorted = malloc(n * sizeof(int64_t));
    memcpy(sorted, nums, n * sizeof(int64_t));
    qsort(sorted, n, sizeof(int64_t), cmp);
    int64_t best = INT64_MAX;
    for (int64_t i = 0; i < n - k + 1; i++) {
        int64_t d = sorted[i + k - 1] - sorted[i];
        if (d < best) best = d;
    }
    free(sorted);
    return best;
}

static int64_t seed = 1984;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t sets[10][1000];
    for (int s = 0; s < 10; s++) {
        for (int i = 0; i < 1000; i++) {
            int64_t a = next_random();
            int64_t b = next_random();
            sets[s][i] = (a * 32768 + b) % 100001;
        }
    }
    int64_t check = 0;
    for (int c = 0; c < 20000; c++) {
        int64_t k = 1 + check % 1000;
        check = (check * 31 + minimum_difference(sets[check % 10], 1000, k) + 1) % 1000000007;
    }
    printf("20000 calls: checksum %lld\n", (long long)check);
    return 0;
}

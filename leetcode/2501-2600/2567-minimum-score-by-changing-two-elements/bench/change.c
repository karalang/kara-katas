// LeetCode #2567 bench, C: the ★ arm (sort with qsort, then the least
// spread left after changing two ends) over 600 arrays of 3000 numbers,
// 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ARRAYS 600
#define NUMS 3000

static int64_t seed = 2567;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t minimize_sum(const int64_t *nums, int64_t n) {
    static int64_t a[NUMS];
    memcpy(a, nums, n * sizeof(int64_t));
    qsort(a, n, sizeof(int64_t), cmp);
    int64_t best = a[n - 1] - a[2];
    if (a[n - 3] - a[0] < best) best = a[n - 3] - a[0];
    if (a[n - 2] - a[1] < best) best = a[n - 2] - a[1];
    return best;
}

int main(void) {
    static int64_t arrays[ARRAYS][NUMS];
    for (int k = 0; k < ARRAYS; k++)
        for (int i = 0; i < NUMS; i++) arrays[k][i] = wide_random() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int k = 0; k < ARRAYS; k++) arrays[k][next_random() % NUMS] += pass;
        int64_t start = check % ARRAYS;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t v = minimize_sum(arrays[(start + i) % ARRAYS], NUMS);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 600 arrays of 3000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

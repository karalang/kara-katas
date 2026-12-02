// LeetCode #2587: Rearrange Array to Maximize Prefix Score -- the ★ arm
// in C, benched: the same falling sort (qsort with a falling comparator)
// and the same workload as prefix.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define VALUES 100000
#define ARRAYS 4

static int falling(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (y > x) - (y < x);
}

static int64_t sorted[VALUES];

static int64_t max_score(const int64_t *nums, int64_t n) {
    memcpy(sorted, nums, n * sizeof(int64_t));
    qsort(sorted, n, sizeof(int64_t), falling);
    int64_t sum = 0, score = 0;
    for (int64_t i = 0; i < n; i++) {
        sum += sorted[i];
        if (sum <= 0) break;
        score++;
    }
    return score;
}

static int64_t seed = 2587;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t random_value(void) {
    return wide() % 2000001 - 1000000 - 2000;
}

static int64_t arrays[ARRAYS][VALUES];

int main(void) {
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < VALUES; i++) arrays[a][i] = random_value();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 30; pass++) {
        for (int a = 0; a < ARRAYS; a++) {
            int64_t at = wide() % VALUES;
            arrays[a][at] = random_value();
        }
        int64_t start = check % ARRAYS;
        for (int i = 0; i < ARRAYS; i++)
            check = (check * 31 + max_score(arrays[(start + i) % ARRAYS], VALUES) + pass) % 1000000007;
    }
    printf("30 passes over 4 arrays of 100000 values: checksum %lld\n", (long long)check);
    return 0;
}

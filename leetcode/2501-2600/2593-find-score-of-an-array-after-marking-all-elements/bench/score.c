// LeetCode #2593: Find Score of an Array After Marking All Elements --
// the ★ arm in C, benched: the same indices sorted by (value, index) with
// qsort, the same marks, and the same workload as score.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define VALUES 100000
#define ARRAYS 4

static const int64_t *values;

static int by_value(const void *a, const void *b) {
    int64_t i = *(const int64_t *)a, j = *(const int64_t *)b;
    if (values[i] != values[j]) return (values[i] > values[j]) - (values[i] < values[j]);
    return (i > j) - (i < j);
}

static int64_t order[VALUES];
static char marked[VALUES + 2];

static int64_t find_score(const int64_t *nums, int64_t n) {
    for (int64_t i = 0; i < n; i++) order[i] = i;
    values = nums;
    qsort(order, n, sizeof(int64_t), by_value);
    memset(marked, 0, n + 2);
    int64_t score = 0;
    for (int64_t k = 0; k < n; k++) {
        int64_t i = order[k];
        if (!marked[i + 1]) {
            score += nums[i];
            marked[i] = marked[i + 1] = marked[i + 2] = 1;
        }
    }
    return score;
}

static int64_t seed = 2593;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t random_value(void) {
    return wide() % 1000000 + 1;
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
            check = (check * 31 + find_score(arrays[(start + i) % ARRAYS], VALUES) + pass) % 1000000007;
    }
    printf("30 passes over 4 arrays of 100000 values: checksum %lld\n", (long long)check);
    return 0;
}

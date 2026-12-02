// LeetCode #1887: Reduction Operations to Make the Array Elements Equal -- the
// bench in C: the same ★ algorithm and workload as reduction_operations.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 50000
#define CASES 20

static int64_t cases[CASES][N];

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t reduction_operations(const int64_t *nums, int n) {
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    memcpy(sorted, nums, sizeof(int64_t) * n);
    qsort(sorted, n, sizeof(int64_t), cmp_i64);
    int64_t below = 0, ops = 0;
    for (int i = 1; i < n; i++) {
        if (sorted[i] != sorted[i - 1]) below++;
        ops += below;
    }
    free(sorted);
    return ops;
}

static int64_t seed = 1887;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < CASES; c++)
        for (int i = 0; i < N; i++) cases[c][i] = 1 + next_random() % 50000;
    int64_t check = 0;
    for (int64_t call = 0; call < 300; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + reduction_operations(cases[c], N)) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}

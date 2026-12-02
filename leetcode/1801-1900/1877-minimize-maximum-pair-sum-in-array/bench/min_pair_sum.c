// LeetCode #1877: Minimize Maximum Pair Sum in Array -- the bench in C: the
// same ★ algorithm and workload as min_pair_sum.kara, sorting with qsort.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 1877;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int by_value(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t min_pair_sum(const int64_t *nums, int64_t n) {
    int64_t *sorted = malloc(n * sizeof(int64_t));
    memcpy(sorted, nums, n * sizeof(int64_t));
    qsort(sorted, n, sizeof(int64_t), by_value);
    int64_t most = 0;
    for (int64_t i = 0; i < n / 2; i++) {
        int64_t sum = sorted[i] + sorted[n - 1 - i];
        if (sum > most) most = sum;
    }
    free(sorted);
    return most;
}

int main(void) {
    static int64_t lists[200][10000];
    for (int k = 0; k < 200; k++)
        for (int i = 0; i < 10000; i++) lists[k][i] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t call = 0; call < 1000; call++) {
        int64_t most = min_pair_sum(lists[(check * 7 + call) % 200], 10000);
        check = (check * 31 + most) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}

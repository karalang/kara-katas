// LeetCode #2659: Make Array Empty -- the ★ arm in C, benched: the places
// sorted by their numbers, a trip round the array counted for every step
// backwards, and the same workload as empty.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 200000

static int64_t seed = 2659;
static const int64_t *keys;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t place(int64_t n) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % n;
}

static int by_key(const void *x, const void *y) {
    int64_t a = keys[*(const int64_t *)x];
    int64_t b = keys[*(const int64_t *)y];
    return (a > b) - (a < b);
}

static int64_t count_operations_to_empty_array(const int64_t *nums, int64_t n) {
    int64_t *order = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) order[i] = i;
    keys = nums;
    qsort(order, n, sizeof(int64_t), by_key);
    int64_t ops = n;
    for (int64_t i = 1; i < n; i++)
        if (order[i] < order[i - 1]) ops += n - i;
    free(order);
    return ops;
}

static void swap(int64_t *v, int64_t i, int64_t j) {
    int64_t t = v[i];
    v[i] = v[j];
    v[j] = t;
}

int main(void) {
    static int64_t nums[N];
    for (int64_t x = 0; x < N; x++) nums[x] = 7 * x - 100000;
    for (int64_t i = N - 1; i >= 1; i--) {
        int64_t j = place(i + 1);
        swap(nums, i, j);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 30; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t i = place(N);
            int64_t j = place(N);
            swap(nums, i, j);
        }
        int64_t answer = count_operations_to_empty_array(nums, N);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("30 passes over 200000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

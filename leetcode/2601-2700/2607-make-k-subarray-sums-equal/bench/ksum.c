// LeetCode #2607: Make K-Subarray Sums Equal -- the ★ arm in C, benched:
// the same gcd groups and medians (qsort for the sorts), and the same
// workload as ksum.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t gcd(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t group[N];

static int64_t make_sub_k_sum_equal(const int64_t *arr, int64_t n, int64_t k) {
    int64_t g = gcd(n, k), total = 0;
    for (int64_t start = 0; start < g; start++) {
        int64_t m = 0;
        for (int64_t i = start; i < n; i += g) group[m++] = arr[i];
        qsort(group, m, sizeof(int64_t), cmp);
        int64_t median = group[m / 2];
        for (int64_t j = 0; j < m; j++) total += group[j] > median ? group[j] - median : median - group[j];
    }
    return total;
}

static int64_t seed = 2607;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t arr[N];

int main(void) {
    for (int i = 0; i < N; i++) arr[i] = wide() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int j = 0; j < 10; j++) {
            int64_t i = next_random() % N;
            arr[i] = wide() % 1000000000 + 1;
        }
        int64_t k = wide() % N + 1;
        check = (check * 31 + make_sub_k_sum_equal(arr, N, k) % 1000000007 + pass) % 1000000007;
    }
    printf("200 passes over 100000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

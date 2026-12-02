// LeetCode #2604: Minimum Time to Eat All Grains -- the ★ arm in C,
// benched: the same binary search and greedy sweep (qsort for the sorts),
// and the same workload as grains.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 20000

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int every_grain_eaten(const int64_t *hens, int n, const int64_t *grains, int m, int64_t t) {
    int j = 0;
    for (int i = 0; i < n; i++) {
        int64_t h = hens[i];
        if (j == m) break;
        int64_t reach = h + t;
        if (grains[j] < h) {
            int64_t d = h - grains[j];
            if (d > t) return 0;
            int64_t a = h + t - 2 * d, b = h + (t - d) / 2;
            reach = a > b ? a : b;
        }
        while (j < m && grains[j] <= reach) j++;
    }
    return j == m;
}

static int64_t minimum_time(const int64_t *hens0, const int64_t *grains0) {
    static int64_t hens[N], grains[N];
    memcpy(hens, hens0, sizeof hens);
    memcpy(grains, grains0, sizeof grains);
    qsort(hens, N, sizeof(int64_t), cmp);
    qsort(grains, N, sizeof(int64_t), cmp);
    int64_t lo = 0;
    int64_t d0 = hens[0] - grains[0];
    int64_t hi = (d0 < 0 ? -d0 : d0) + grains[N - 1] - grains[0];
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (every_grain_eaten(hens, N, grains, N, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

static int64_t seed = 2604;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    static int64_t hens[N], grains[N];
    for (int i = 0; i < N; i++) hens[i] = wide() % 1000000001;
    for (int i = 0; i < N; i++) grains[i] = wide() % 1000000001;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 60; pass++) {
        for (int k = 0; k < 10; k++) {
            int64_t i = wide() % N;
            hens[i] = wide() % 1000000001;
            int64_t j = wide() % N;
            grains[j] = wide() % 1000000001;
        }
        check = (check * 31 + minimum_time(hens, grains) + pass) % 1000000007;
    }
    printf("60 passes over 20000 hens and 20000 grains: checksum %lld\n", (long long)check);
    return 0;
}

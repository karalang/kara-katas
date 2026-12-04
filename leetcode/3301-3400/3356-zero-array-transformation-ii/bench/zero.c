// LeetCode #3356 -- the bench in C, the ★ arm: a binary search on the
// number of queries used, each guess checked with a difference array of
// the first k queries' values; -1 when all of them fall short.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define ROUNDS 24

static int covered(const int64_t *nums, int64_t n, const int64_t (*queries)[3], int64_t k) {
    int64_t *delta = calloc(n + 1, sizeof(int64_t));
    for (int64_t j = 0; j < k; j++) {
        delta[queries[j][0]] += queries[j][2];
        delta[queries[j][1] + 1] -= queries[j][2];
    }
    int64_t reach = 0;
    int ok = 1;
    for (int64_t i = 0; i < n; i++) {
        reach += delta[i];
        if (reach < nums[i]) {
            ok = 0;
            break;
        }
    }
    free(delta);
    return ok;
}

static int64_t min_zero_array(const int64_t *nums, int64_t n, const int64_t (*queries)[3], int64_t q) {
    if (!covered(nums, n, queries, q)) {
        return -1;
    }
    int64_t lo = 0;
    int64_t hi = q;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (covered(nums, n, queries, mid)) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 10^5 random ranges of values 1 to 5 over 10^5 places, the
    // constraints' most, drawn once; then 24 rounds, the r-th with the
    // values the reach of the first 4000 * r ranges, less one at every
    // other place
    int64_t seed = 3356;
    static int64_t queries[N][3];
    for (int64_t j = 0; j < N; j++) {
        int64_t a = next_random(&seed) % N;
        int64_t b = next_random(&seed) % N;
        int64_t v = 1 + next_random(&seed) % 5;
        queries[j][0] = a < b ? a : b;
        queries[j][1] = a < b ? b : a;
        queries[j][2] = v;
    }
    static int64_t delta[N + 1];
    static int64_t nums[N];
    int64_t total = 0;
    int64_t check = 0;
    for (int64_t r = 1; r <= ROUNDS; r++) {
        for (int64_t i = 0; i <= N; i++) {
            delta[i] = 0;
        }
        for (int64_t j = 0; j < 4000 * r; j++) {
            delta[queries[j][0]] += queries[j][2];
            delta[queries[j][1] + 1] -= queries[j][2];
        }
        int64_t reach = 0;
        for (int64_t i = 0; i < N; i++) {
            reach += delta[i];
            int64_t v = reach - (i + r) % 2;
            nums[i] = v > 0 ? v : 0;
        }
        int64_t got = min_zero_array(nums, N, (const int64_t (*)[3])queries, N);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("%d rounds over %d ranges: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}

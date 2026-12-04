// LeetCode #3366 -- the bench in C, the ★ arm: a table of the least sum so
// far for each count of halvings and of subtractions spent, each value
// taking one of five ways.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100
#define ROUNDS 50

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t min_array_sum(const int64_t *nums, int64_t n, int64_t k, int64_t op1, int64_t op2) {
    const int64_t unset = INT64_MAX;
    int64_t w = op2 + 1;
    int64_t *best = malloc((op1 + 1) * w * sizeof(int64_t));
    for (int64_t i = 0; i < (op1 + 1) * w; i++) best[i] = unset;
    best[0] = 0;
    for (int64_t v = 0; v < n; v++) {
        int64_t x = nums[v];
        int64_t half = (x + 1) / 2;
        int64_t *next = malloc((op1 + 1) * w * sizeof(int64_t));
        for (int64_t i = 0; i < (op1 + 1) * w; i++) next[i] = unset;
        for (int64_t a = 0; a < op1 + 1; a++) {
            for (int64_t b = 0; b < op2 + 1; b++) {
                int64_t here = best[a * w + b];
                if (here == unset) continue;
                next[a * w + b] = min64(next[a * w + b], here + x);
                if (a < op1) next[(a + 1) * w + b] = min64(next[(a + 1) * w + b], here + half);
                if (b < op2 && x >= k) next[a * w + b + 1] = min64(next[a * w + b + 1], here + x - k);
                if (a < op1 && b < op2) {
                    int64_t both = unset;
                    if (half >= k) both = half - k;
                    if (x >= k) both = min64(both, (x - k + 1) / 2);
                    if (both != unset) next[(a + 1) * w + b + 1] = min64(next[(a + 1) * w + b + 1], here + both);
                }
            }
        }
        free(best);
        best = next;
    }
    int64_t out = unset;
    for (int64_t i = 0; i < (op1 + 1) * w; i++) out = min64(out, best[i]);
    free(best);
    return out;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 100 values up to 10^5, the constraints' most, drawn once; then 50
    // rounds, the r-th with k = 1000 + 2000 r, op1 = 100 - r % 30 and
    // op2 = 70 + r % 30
    int64_t seed = 3366;
    int64_t nums[N];
    for (int64_t i = 0; i < N; i++) {
        int64_t hi = next_random(&seed);
        int64_t lo = next_random(&seed);
        nums[i] = (hi * 32768 + lo) % 100001;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        int64_t got = min_array_sum(nums, N, 1000 + 2000 * r, 100 - r % 30, 70 + r % 30);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d rounds over %d values: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}

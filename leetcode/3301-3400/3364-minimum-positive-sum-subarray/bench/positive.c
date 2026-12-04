// LeetCode #3364 -- the bench in C, the ★ arm: prefix sums, so every
// subarray's sum is one difference; each start tried with each length
// from l to r that fits, and the least sum above 0 kept.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100
#define ROUNDS 10000

static int64_t minimum_sum_subarray(const int64_t *nums, int64_t n, int64_t l, int64_t r) {
    int64_t *prefix = malloc((n + 1) * sizeof(int64_t));
    prefix[0] = 0;
    for (int64_t i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
    int64_t best = -1;
    for (int64_t i = 0; i < n; i++) {
        for (int64_t length = l; length < r + 1; length++) {
            if (i + length > n) break;
            int64_t sum = prefix[i + length] - prefix[i];
            if (sum > 0 && (best == -1 || sum < best)) best = sum;
        }
    }
    free(prefix);
    return best;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 100 values from -1000 to 1000, the constraints' most, drawn once;
    // then 10000 rounds, the k-th setting one value and answering with l =
    // 1 + k % 20 and r = 100 - k % 30
    int64_t seed = 3364;
    int64_t nums[N];
    for (int64_t i = 0; i < N; i++) nums[i] = next_random(&seed) % 2001 - 1000;
    int64_t total = 0, check = 0;
    for (int64_t k = 0; k < ROUNDS; k++) {
        nums[k * 37 % N] = k * 7919 % 2001 - 1000;
        int64_t got = minimum_sum_subarray(nums, N, 1 + k % 20, N - k % 30);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("%d rounds over %d values: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}

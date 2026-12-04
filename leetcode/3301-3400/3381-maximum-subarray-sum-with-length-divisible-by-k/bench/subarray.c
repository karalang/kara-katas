// LeetCode #3381 -- the bench in C, the ★ arm: a subarray is the
// difference of two prefix sums, and its length divides by k exactly when
// the two prefixes leave the same remainder by k; walking the prefix sums,
// each takes away the least prefix sum seen before at its remainder, kept
// one per remainder with a flag for none yet, malloced and freed each call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 200000

static int64_t max_subarray_sum(const int64_t *nums, int64_t n, int64_t k) {
    int64_t *least = malloc(k * sizeof(int64_t));
    char *seen = calloc(k, 1);
    least[0] = 0;
    seen[0] = 1;
    int64_t prefix = 0, best = INT64_MIN;
    for (int64_t i = 0; i < n; i++) {
        prefix += nums[i];
        int64_t r = (i + 1) % k;
        if (seen[r]) {
            if (prefix - least[r] > best) best = prefix - least[r];
            if (prefix < least[r]) least[r] = prefix;
        } else {
            least[r] = prefix;
            seen[r] = 1;
        }
    }
    free(least);
    free(seen);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

// a value from -top to top, three draws since a draw is less than 32768
static int64_t value(int64_t *seed, int64_t top) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    int64_t c = next_random(seed);
    return ((a * 32768 + b) * 32768 + c) % (2 * top + 1) - top;
}

int main(void) {
    // 2 * 10^5 values from -10^9 to 10^9, the constraints' most, drawn
    // once; then 130 rounds, the r-th setting one value anew and answering
    // with k = 1 + 7919 r % 1000
    static int64_t nums[N];
    int64_t seed = 3381;
    for (int64_t i = 0; i < N; i++) nums[i] = value(&seed, 1000000000);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 130; r++) {
        nums[r * 104729 % N] = value(&seed, 1000000000);
        int64_t got = max_subarray_sum(nums, N, 1 + 7919 * r % 1000);
        total += got;
        check = (check * 31 + got % 1000000007 + 1000000007) % 1000000007;
    }
    printf("130 rounds over 200000 values: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

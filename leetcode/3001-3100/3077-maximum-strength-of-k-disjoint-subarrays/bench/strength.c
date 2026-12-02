// LeetCode #3077 bench -- the ★ arm: one pass, for every j the best
// strength with the jth subarray ending at the current value and ending
// anywhere so far.
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long max2(long long a, long long b) { return a > b ? a : b; }

static long long maximum_strength(const long long *nums, int n, long long k, long long *open, long long *best) {
    long long none = LLONG_MIN / 2;
    for (long long j = 0; j <= k; j++) open[j] = best[j] = none;
    best[0] = 0;
    for (int i = 0; i < n; i++) {
        long long x = nums[i];
        for (long long j = k; j >= 1; j--) {
            long long weight = j % 2 == 1 ? k - j + 1 : j - k - 1;
            open[j] = max2(open[j], best[j - 1]) + weight * x;
            best[j] = max2(best[j], open[j]);
        }
    }
    return best[k];
}

int main(void) {
    int count = 10, size = 10000, rounds = 2;
    long long k = 99;
    long long seed = 3077;
    long long *cases = malloc(sizeof(long long) * count * size);
    long long *open = malloc(sizeof(long long) * (k + 1));
    long long *best = malloc(sizeof(long long) * (k + 1));
    for (int c = 0; c < count; c++)
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            long long magnitude = (hi * 32768 + lo) % 1000000001;
            cases[(long long)c * size + i] = next_random(&seed) % 2 == 0 ? magnitude : -magnitude;
        }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + maximum_strength(cases + (long long)c * size, size, k, open, best) % 1000000007 + round) % 1000000007;
    printf("%d cases of %d values with k = %lld, %d rounds: checksum %lld\n", count, size, k, rounds, check);
    free(cases);
    free(open);
    free(best);
    return 0;
}

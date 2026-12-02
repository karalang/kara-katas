// LeetCode #3097 bench -- the ★ arm's mirror: the ORs of every subarray
// ending at j kept in place, the walk left stopping at the first that
// already holds the new value's bits.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long minimum_subarray_length(const long long *nums, long n, long long k) {
    long long *ors = malloc(sizeof(long long) * n);
    memcpy(ors, nums, sizeof(long long) * n);
    long long best = -1;
    for (long j = 0; j < n; j++) {
        long long x = ors[j];
        if (x >= k) {
            free(ors);
            return 1;
        }
        long i = j;
        while (i > 0) {
            i--;
            if ((ors[i] | x) == ors[i]) break;
            ors[i] |= x;
            if (ors[i] >= k && (best < 0 || j - i + 1 < best)) best = j - i + 1;
        }
    }
    free(ors);
    return best;
}

static long long seed = 3097;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 8;
    const long size = 200000;
    long long **cases = malloc(sizeof(long long *) * count);
    for (int c = 0; c < count; c++) {
        cases[c] = malloc(sizeof(long long) * size);
        for (long j = 0; j < size; j++) {
            // one of 30 bits in each value, and a second with chance 1/4
            long long v = 1LL << (next_random() % 30);
            if (next_random() % 4 == 0) {
                long long b = next_random() % 30;
                v |= 1LL << b;
            }
            cases[c][j] = v;
        }
    }
    long long check = 0;
    for (int i = 0; i < count; i++) {
        long long k = (1LL << 30) - 1 - 1000LL * i;
        check = (check * 31 + minimum_subarray_length(cases[i], size, k) + 1) % 1000000007;
    }
    printf("%d arrays of %ld values: checksum %lld\n", count, size, check);
    for (int c = 0; c < count; c++) free(cases[c]);
    free(cases);
    return 0;
}

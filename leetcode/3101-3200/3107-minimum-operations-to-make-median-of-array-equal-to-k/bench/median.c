// LeetCode #3107 bench -- the ★ arm's mirror: sorted, the median at n / 2
// rises to k with every value above it still below k, or falls to k
// with every value below it still above k.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int compare(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long min_operations_to_make_median_k(const long long *nums, long n, long long k, long long *sorted) {
    memcpy(sorted, nums, sizeof(long long) * n);
    qsort(sorted, n, sizeof(long long), compare);
    long middle = n / 2;
    long long ops = 0;
    if (sorted[middle] < k) {
        for (long i = middle; i < n && sorted[i] < k; i++) ops += k - sorted[i];
    } else {
        for (long i = middle; i >= 0 && sorted[i] > k; i--) ops += sorted[i] - k;
    }
    return ops;
}

static long long seed = 3107;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 20;
    const long size = 200000;
    long long *cases = malloc(sizeof(long long) * count * size);
    for (long j = 0; j < count * size; j++) {
        long long high = next_random();
        long long low = next_random();
        cases[j] = 1 + (high * 32768 + low) % 1000000000;
    }
    long long *sorted = malloc(sizeof(long long) * size);
    long long check = 0;
    for (int r = 0; r < count; r++) {
        // k a tenth of the way up, at the middle, and nine tenths up
        long long ks[3] = {100000000LL + r, 500000000LL + r, 900000000LL + r};
        for (int t = 0; t < 3; t++)
            check = (check * 31 + min_operations_to_make_median_k(cases + (long)r * size, size, ks[t], sorted)) % 1000000007;
    }
    printf("%d arrays of %ld values, 3 targets each: checksum %lld\n", count, size, check);
    free(sorted);
    free(cases);
    return 0;
}

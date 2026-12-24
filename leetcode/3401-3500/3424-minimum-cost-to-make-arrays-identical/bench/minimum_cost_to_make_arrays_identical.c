// LeetCode #3424 bench -- C: the star arm (the
// in-place sum against k plus the sorted sum; C has
// no zip iterator, so the sums are index loops and
// the sorts are qsort on copies) on 100 queries
// from the LCG, each two arrays of 20000 values in
// -100000..100000 with k drawn first per query as
// (draw % 2001) * 1000000, so both regimes occur.
// The checksum folds in each answer. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_ll(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

static long long min_cost(const long long *arr, const long long *brr,
                          long long n, long long k,
                          long long *a, long long *b) {
    long long inplace = 0;
    for (long long i = 0; i < n; i++) {
        long long d = arr[i] - brr[i];
        inplace += d < 0 ? -d : d;
    }
    memcpy(a, arr, n * sizeof(long long));
    memcpy(b, brr, n * sizeof(long long));
    qsort(a, n, sizeof(long long), cmp_ll);
    qsort(b, n, sizeof(long long), cmp_ll);
    long long sorted = 0;
    for (long long i = 0; i < n; i++) {
        long long d = a[i] - b[i];
        sorted += d < 0 ? -d : d;
    }
    long long rearranged = k + sorted;
    return inplace < rearranged ? inplace : rearranged;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3424;
    long long check = 0;
    long long *arr = malloc(20000 * sizeof(long long));
    long long *brr = malloc(20000 * sizeof(long long));
    long long *a = malloc(20000 * sizeof(long long));
    long long *b = malloc(20000 * sizeof(long long));
    for (int q = 0; q < 100; q++) {
        long long k = (next_random(&seed) % 2001) * 1000000;
        for (int i = 0; i < 20000; i++) {
            arr[i] = next_random(&seed) % 200001 - 100000;
        }
        for (int i = 0; i < 20000; i++) {
            brr[i] = next_random(&seed) % 200001 - 100000;
        }
        long long got = min_cost(arr, brr, 20000, k, a, b);
        check = (check * 131 + got) % 1000000007;
    }
    free(arr);
    free(brr);
    free(a);
    free(b);
    printf("100 queries: checksum %lld\n", check);
    return 0;
}

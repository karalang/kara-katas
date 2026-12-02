// LeetCode #1968 bench: ten lists of 10^5 distinct values from 0 to 10^5,
// in random orders, drawn once; then 100 calls of the ★ arm, each on the
// list the checksum so far picks, the answer folded into the checksum.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *x, const void *y) {
    long long a = *(const long long *)x, b = *(const long long *)y;
    return (a > b) - (a < b);
}

// the answer written into a new array of `n` values
static long long *rearrange_array(const long long *nums, long long n) {
    // sorted, then each pair after the first swapped, which zigzags the
    // values: every middle element is above both neighbours or below both,
    // so with distinct values none is their average
    long long *a = malloc(n * sizeof(long long));
    memcpy(a, nums, n * sizeof(long long));
    qsort(a, n, sizeof(long long), cmp);
    for (long long i = 1; i + 1 < n; i += 2) {
        long long t = a[i]; a[i] = a[i + 1]; a[i + 1] = t;
    }
    return a;
}

static long long seed = 1968;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    long long *lists[10];
    for (int k = 0; k < 10; k++) {
        long long *pool = malloc(100001 * sizeof(long long));
        for (long long i = 0; i < 100001; i++) pool[i] = i;
        for (long long i = 100000; i >= 1; i--) {
            long long j = next_random() % (i + 1);
            long long t = pool[i]; pool[i] = pool[j]; pool[j] = t;
        }
        lists[k] = pool;
    }
    long long check = 0;
    for (int r = 0; r < 100; r++) {
        long long *a = rearrange_array(lists[check % 10], 100000);
        for (int i = 0; i < 100000; i++) check = (check * 31 + a[i]) % 1000000007;
        free(a);
    }
    printf("100 calls: checksum %lld\n", check);
    for (int k = 0; k < 10; k++) free(lists[k]);
    return 0;
}

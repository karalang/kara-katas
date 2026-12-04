// LeetCode #1818: Minimum Absolute Sum Difference -- the bench in C: the
// ★ arm over 100 calls on runs of 50000 to 99999 positions cut from two
// lists of 10^5 values from 1 to 10^5, built once, each run's length drawn
// from the checksum so far. Each call copies its run, as `to_vec` does,
// and sorts the copy with qsort.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *x, const void *y) {
    int64_t a = *(const int64_t *)x, b = *(const int64_t *)y;
    return (a > b) - (a < b);
}

static int64_t min_absolute_sum_diff(const int64_t *nums1, const int64_t *nums2, size_t n) {
    int64_t *a = malloc(n * sizeof *a), *b = malloc(n * sizeof *b), *sorted = malloc(n * sizeof *sorted);
    memcpy(a, nums1, n * sizeof *a);
    memcpy(b, nums2, n * sizeof *b);
    memcpy(sorted, a, n * sizeof *sorted);
    qsort(sorted, n, sizeof *sorted, cmp);
    int64_t total = 0, gain = 0;
    for (size_t i = 0; i < n; i++) {
        int64_t diff = a[i] > b[i] ? a[i] - b[i] : b[i] - a[i];
        total += diff;
        size_t lo = 0, hi = n;
        while (lo < hi) {
            size_t mid = lo + (hi - lo) / 2;
            if (sorted[mid] < b[i]) lo = mid + 1; else hi = mid;
        }
        if (lo < n && diff - (sorted[lo] - b[i]) > gain) gain = diff - (sorted[lo] - b[i]);
        if (lo > 0 && diff - (b[i] - sorted[lo - 1]) > gain) gain = diff - (b[i] - sorted[lo - 1]);
    }
    free(a);
    free(b);
    free(sorted);
    return (total - gain) % 1000000007;
}

static int64_t seed = 1818;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t a[100000], b[100000];
    for (int i = 0; i < 100000; i++) {
        int64_t hi = next_random();
        a[i] = 1 + (hi * 32768 + next_random()) % 100000;
        hi = next_random();
        b[i] = 1 + (hi * 32768 + next_random()) % 100000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        size_t n = (size_t)(50000 + (check + call) % 50000);
        check = (check * 31 + min_absolute_sum_diff(a, b, n)) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}

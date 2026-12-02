// LeetCode #1885: Count Pairs in Two Arrays -- the bench in C: the same ★
// algorithm and workload as count_pairs.kara, the differences sorted by
// qsort.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 1885;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t count_pairs(const int64_t *nums1, const int64_t *nums2, int64_t n, int64_t *d) {
    for (int64_t i = 0; i < n; i++) d[i] = nums1[i] - nums2[i];
    qsort(d, n, sizeof(int64_t), cmp);
    int64_t lo = 0, hi = n - 1, count = 0;
    while (lo < hi) {
        if (d[lo] + d[hi] > 0) {
            count += hi - lo;
            hi--;
        } else {
            lo++;
        }
    }
    return count;
}

int main(void) {
    static int64_t a[20][100000], b[20][100000], d[100000];
    for (int k = 0; k < 20; k++) {
        for (int i = 0; i < 100000; i++) a[k][i] = 1 + next_random() % 100000;
        for (int i = 0; i < 100000; i++) b[k][i] = 1 + next_random() % 100000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 200; call++) {
        int64_t k = (check * 7 + call) % 20;
        check = (check * 31 + count_pairs(a[k], b[k], 100000, d)) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    return 0;
}

/* LeetCode #2519 bench -- C: the star arm (coordinate
   compression plus a Fenwick tree in both directions) on
   100 random cases from the LCG: 1..32768 elements each,
   k in 1..100, values 1..32768 (the LCG output range,
   shifted by one). The arrays live in fixed buffers where
   the others allocate a vector per case. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long k_big_indices(const long long *nums, long long n, long long k) {
    static long long distinct[32768];
    static long long ranks[32768];
    static long long tree[32770];
    static char left_ok[32768];
    memcpy(distinct, nums, (size_t)n * sizeof(long long));
    qsort(distinct, (size_t)n, sizeof(long long), cmp_ll);
    long long size = 0;
    for (long long i = 0; i < n; i++) {
        if (i == 0 || distinct[i] != distinct[size - 1]) {
            distinct[size++] = distinct[i];
        }
    }
    for (long long i = 0; i < n; i++) {
        long long lo = 0, hi = size;
        while (lo < hi) {
            long long mid = (lo + hi) / 2;
            if (distinct[mid] < nums[i]) lo = mid + 1; else hi = mid;
        }
        ranks[i] = lo + 1;
    }
    memset(tree, 0, (size_t)(size + 2) * sizeof(long long));
    for (long long i = 0; i < n; i++) {
        long long total = 0;
        for (long long j = ranks[i] - 1; j > 0; j -= j & -j) total += tree[j];
        left_ok[i] = total >= k;
        for (long long j = ranks[i]; j <= size; j += j & -j) tree[j] += 1;
    }
    memset(tree, 0, (size_t)(size + 2) * sizeof(long long));
    long long ans = 0;
    for (long long i = n - 1; i >= 0; i--) {
        long long total = 0;
        for (long long j = ranks[i] - 1; j > 0; j -= j & -j) total += tree[j];
        if (left_ok[i] && total >= k) ans += 1;
        for (long long j = ranks[i]; j <= size; j += j & -j) tree[j] += 1;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2519;
    long long check = 0;
    static long long nums[32768];
    for (int c = 0; c < 100; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        long long k = 1 + next_random(&seed) % 100;
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed);
        }
        long long got = k_big_indices(nums, n, k);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}

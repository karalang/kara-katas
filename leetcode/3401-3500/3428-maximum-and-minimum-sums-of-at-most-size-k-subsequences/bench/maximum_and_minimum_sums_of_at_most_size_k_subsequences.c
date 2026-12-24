// LeetCode #3428 bench -- C: the star arm (sort,
// then a[i] * (F[i] + F[n-1-i]) with F from a
// truncated Pascal row; C has no sort method, so
// qsort with a comparator) on 10 arrays from the
// LCG, each 20000 values in 0..32767 with k = 70,
// the constraint maximum for k at a fifth of the
// maximum n, so the O(n k) counting is measurable.
// The checksum folds in each answer. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static int cmp_ll(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

static long long min_max_sums(long long *a, long long n, long long k,
                              long long *cur, long long *f) {
    if (k <= 0 || n == 0) {
        return 0;
    }
    long long kk = k < n ? k : n;
    qsort(a, (size_t)n, sizeof(long long), cmp_ll);
    for (long long t = 0; t < kk; t++) {
        cur[t] = 0;
    }
    cur[0] = 1;
    f[0] = 1;
    for (long long m = 0; m < n - 1; m++) {
        long long v = (2 * f[m] - cur[kk - 1]) % 1000000007LL;
        f[m + 1] = v < 0 ? v + 1000000007LL : v;
        for (long long t = kk - 1; t >= 1; t--) {
            cur[t] = (cur[t] + cur[t - 1]) % 1000000007LL;
        }
    }
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        long long ways = f[i] + f[n - 1 - i];
        long long x = a[i] % 1000000007LL;
        if (x < 0) {
            x += 1000000007LL;
        }
        ans = (ans + x * ways) % 1000000007LL;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3428;
    long long check = 0;
    long long *nums = malloc(20000 * sizeof(long long));
    long long *cur = malloc(70 * sizeof(long long));
    long long *f = malloc(20000 * sizeof(long long));
    for (int q = 0; q < 10; q++) {
        for (int i = 0; i < 20000; i++) {
            nums[i] = next_random(&seed);
        }
        long long got = min_max_sums(nums, 20000, 70, cur, f);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    free(cur);
    free(f);
    printf("10 queries: checksum %lld\n", check);
    return 0;
}

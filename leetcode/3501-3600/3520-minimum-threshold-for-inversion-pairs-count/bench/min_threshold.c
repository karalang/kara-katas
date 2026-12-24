// LeetCode #3520 bench -- C: the star arm
// (binary search the threshold, Fenwick
// counting of the pairs with difference
// in [1, x], early stop at k) on 6 arrays
// of n = 10000 values in 1..=1000000000
// from the LCG (seed 3520, two draws per
// value combined as
// (r1 * 32768 + r2) % 1000000000), each
// queried once with k = 12500000
// (n^2 / 8, about half the expected
// positive inversion pairs). Generation
// is inside the timed region; the queries
// dominate it. The checksum folds in each
// answer + 1.
#include <stdio.h>
#include <stdlib.h>

#define N 10000

static long long nums[N];
static long long vals[N];
static long long bit[N + 2];

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    if (x < y) return -1;
    if (x > y) return 1;
    return 0;
}

/* First index i in vals[0..m] with
 * vals[i] >= target. */
static long long lower_bound(long long m,
        long long target) {
    long long lo = 0;
    long long hi = m;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (vals[mid] < target)
            lo = mid + 1;
        else
            hi = mid;
    }
    return lo;
}

/* First index i in vals[0..m] with
 * vals[i] > target. */
static long long upper_bound(long long m,
        long long target) {
    long long lo = 0;
    long long hi = m;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (vals[mid] <= target)
            lo = mid + 1;
        else
            hi = mid;
    }
    return lo;
}

static void fenwick_add(long long m, long long idx,
        long long delta) {
    long long i = idx + 1;
    while (i < m + 2) {
        bit[i] += delta;
        i += i & -i;
    }
}

static long long fenwick_sum(long long idx) {
    long long total = 0;
    long long i = idx;
    while (i > 0) {
        total += bit[i];
        i -= i & -i;
    }
    return total;
}

static long long count_pairs(long long m,
        long long x, long long cap) {
    for (long long i = 0; i < m + 2; i++)
        bit[i] = 0;
    long long total = 0;
    for (int j = 0; j < N; j++) {
        long long v = nums[j];
        long long lo = lower_bound(m, v + 1);
        long long hi = upper_bound(m, v + x);
        total += fenwick_sum(hi) - fenwick_sum(lo);
        if (total >= cap)
            return total;
        fenwick_add(m, lower_bound(m, v), 1);
    }
    return total;
}

static long long min_threshold(long long k) {
    if (k < 1)
        return -1;
    for (int i = 0; i < N; i++)
        vals[i] = nums[i];
    qsort(vals, N, sizeof(long long), cmp_ll);
    long long m = 0;
    for (int i = 0; i < N; i++) {
        if (m == 0 || vals[i] != vals[m - 1])
            vals[m++] = vals[i];
    }
    long long lo = 1;
    long long hi = vals[m - 1] - vals[0];
    if (hi < 1)
        return -1;
    long long ans = -1;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        if (count_pairs(m, mid, k) >= k) {
            ans = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3520;
    long long check = 0;
    for (int a = 0; a < 6; a++) {
        for (int i = 0; i < N; i++) {
            long long r1 = next_random(&seed);
            long long r2 = next_random(&seed);
            nums[i] =
                1 + (r1 * 32768 + r2) % 1000000000;
        }
        long long ans = min_threshold(12500000);
        check = (check * 131 + ans + 1) % 1000000007;
    }
    printf("6 arrays: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2557 bench -- C: the star arm (binary search
   on the threshold against sorted banned prefix sums) on
   20 random cases from the LCG: 1..32768 banned values
   in [1, 10^9] each, n = 10^9, and a max_sum of
   10^9..10^15 in steps of 10^9, so the sort of the banned
   list is the work and the answer runs into the tens of
   millions. Banned values and prefix sums live in fixed
   buffers where the others allocate a vector per case. */
#include <stdio.h>
#include <stdlib.h>

static int before(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

/* first index with barred[i] > t, i.e. the count <= t */
static long long partition_point(const long long *barred,
                                 long long len, long long t) {
    long long lo = 0;
    long long hi = len;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (barred[mid] <= t) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static long long max_count(long long *banned, long long blen,
                           long long n, long long max_sum,
                           long long *prefix) {
    if (n <= 0 || max_sum <= 0) {
        return 0;
    }
    long long len = 0;
    for (long long i = 0; i < blen; i++) {
        if (banned[i] >= 1 && banned[i] <= n) {
            banned[len++] = banned[i];
        }
    }
    qsort(banned, (size_t)len, sizeof(long long), before);
    long long deduped = 0;
    for (long long i = 0; i < len; i++) {
        if (deduped == 0 || banned[i] != banned[deduped - 1]) {
            banned[deduped++] = banned[i];
        }
    }
    len = deduped;
    long long sum = 0;
    for (long long i = 0; i < len; i++) {
        sum += banned[i];
        prefix[i] = sum;
    }
    long long lo = 0;
    long long hi = n;
    while (lo < hi) {
        long long mid = lo + (hi - lo + 1) / 2;
        long long k = partition_point(banned, len, mid);
        long long banned_sum = k == 0 ? 0 : prefix[k - 1];
        if (mid * (mid + 1) / 2 - banned_sum <= max_sum) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    return lo - partition_point(banned, len, lo);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long wide_random(long long *seed) {
    return next_random(seed) * 32768 + next_random(seed);
}

int main(void) {
    long long seed = 2557;
    long long check = 0;
    static long long banned[100000];
    static long long prefix[100000];
    for (int c = 0; c < 20; c++) {
        long long blen = 1 + next_random(&seed) % 100000;
        for (long long i = 0; i < blen; i++) {
            banned[i] = 1 + wide_random(&seed) % 1000000000;
        }
        long long max_sum =
            (wide_random(&seed) % 1000000 + 1) * 1000000000LL;
        long long got =
            max_count(banned, blen, 1000000000, max_sum, prefix);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}

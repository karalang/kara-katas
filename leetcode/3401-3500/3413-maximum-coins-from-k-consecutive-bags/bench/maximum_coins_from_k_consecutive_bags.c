// LeetCode #3413 bench -- C: the star arm (candidate
// starts l and r - k + 1 scored by prefix sums and
// binary search over the sorted segments) on 10
// queries from the LCG, each 100000 non-overlapping
// segments built left to right (length 1..1000,
// c 1..1000, gap 0..999) and then reversed so the
// sort has work to do, with k = 1000000. The checksum
// folds in each answer. Generation is inside the
// timed region.
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long l, r, c;
} Seg;

static int seg_cmp(const void *a, const void *b) {
    const Seg *x = a;
    const Seg *y = b;
    if (x->l != y->l) {
        return x->l < y->l ? -1 : 1;
    }
    if (x->r != y->r) {
        return x->r < y->r ? -1 : 1;
    }
    if (x->c != y->c) {
        return x->c < y->c ? -1 : 1;
    }
    return 0;
}

/* first index with ends[i] >= s */
static long long lower_bound(const long long *ends, long long n, long long s) {
    long long lo = 0, hi = n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (ends[mid] < s) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

/* first index with starts[i] > e */
static long long upper_bound(const long long *starts, long long n, long long e) {
    long long lo = 0, hi = n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (starts[mid] <= e) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static long long window_sum(const Seg *seg, const long long *pref,
                            const long long *starts, const long long *ends,
                            long long n, long long s, long long k) {
    long long e = s + k - 1;
    long long i = lower_bound(ends, n, s);
    long long j_plus = upper_bound(starts, n, e);
    if (i >= j_plus) {
        return 0;
    }
    long long tot = pref[j_plus] - pref[i];
    if (seg[i].l < s) {
        tot -= (s - seg[i].l) * seg[i].c;
    }
    long long j = j_plus - 1;
    if (seg[j].r > e) {
        tot -= (seg[j].r - e) * seg[j].c;
    }
    return tot;
}

static long long maximum_coins(const Seg *coins, long long n, long long k) {
    if (n == 0 || k <= 0) {
        return 0;
    }
    Seg *seg = malloc(n * sizeof(Seg));
    for (long long i = 0; i < n; i++) {
        seg[i] = coins[i];
    }
    qsort(seg, n, sizeof(Seg), seg_cmp);
    long long *pref = malloc((n + 1) * sizeof(long long));
    long long *starts = malloc(n * sizeof(long long));
    long long *ends = malloc(n * sizeof(long long));
    pref[0] = 0;
    for (long long i = 0; i < n; i++) {
        pref[i + 1] = pref[i] + (seg[i].r - seg[i].l + 1) * seg[i].c;
        starts[i] = seg[i].l;
        ends[i] = seg[i].r;
    }
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        long long a = window_sum(seg, pref, starts, ends, n, seg[i].l, k);
        long long b = window_sum(seg, pref, starts, ends, n, seg[i].r - k + 1, k);
        if (a > ans) {
            ans = a;
        }
        if (b > ans) {
            ans = b;
        }
    }
    free(seg);
    free(pref);
    free(starts);
    free(ends);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3413;
    long long check = 0;
    Seg *segs = malloc(100000 * sizeof(Seg));
    for (int q = 0; q < 10; q++) {
        long long x = 1;
        for (int i = 0; i < 100000; i++) {
            long long len = 1 + next_random(&seed) % 1000;
            long long c = 1 + next_random(&seed) % 1000;
            long long gap = next_random(&seed) % 1000;
            segs[i].l = x;
            segs[i].r = x + len - 1;
            segs[i].c = c;
            x += len + gap;
        }
        for (int i = 0; i < 50000; i++) {
            Seg tmp = segs[i];
            segs[i] = segs[99999 - i];
            segs[99999 - i] = tmp;
        }
        check = (check * 131 + maximum_coins(segs, 100000, 1000000)) % 1000000007;
    }
    free(segs);
    printf("10 queries: checksum %lld\n", check);
    return 0;
}

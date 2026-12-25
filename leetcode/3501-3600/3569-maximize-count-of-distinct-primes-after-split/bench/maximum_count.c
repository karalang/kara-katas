// LeetCode #3569 bench -- C: the star
// arm (sieve, per-prime occurrence
// sets, lazy segment tree over split
// positions with range-add and root
// maximum; each answer is the distinct
// prime count plus the largest number
// of prime intervals [first, last)
// covering one split position) on 20
// cases of n = 20000 and q = 20000
// generated in the loop from the LCG
// (seed 3569, continuing across cases):
// each value combines two draws as (hi
// * 32768 + lo) % 100000 + 1, and each
// query is an index draw modulo 20000
// followed by a value drawn the same
// way. Generation is inside the timed
// region for every implementation, and
// so is the sieve and occurrence-set
// build inside maximum_count, which
// runs once per case. The sink folds
// every answer as check = (check * 131
// + got) % 1000000007. Occurrence sets
// are sorted dynamic arrays, one per
// value, read through their first and
// last elements.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    long long *data;
    long long len;
    long long cap;
} OccSet;

static void occ_insert(OccSet *set,
        long long x) {
    long long lo = 0, hi = set->len;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (set->data[mid] < x) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    if (lo < set->len
            && set->data[lo] == x) {
        return;
    }
    if (set->len == set->cap) {
        set->cap = set->cap ? set->cap * 2 : 4;
        set->data = realloc(set->data,
            (size_t)set->cap
                * sizeof(long long));
    }
    memmove(set->data + lo + 1,
        set->data + lo,
        (size_t)(set->len - lo)
            * sizeof(long long));
    set->data[lo] = x;
    set->len += 1;
}

static void occ_remove(OccSet *set,
        long long x) {
    long long lo = 0, hi = set->len;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (set->data[mid] < x) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    if (lo >= set->len
            || set->data[lo] != x) {
        return;
    }
    memmove(set->data + lo,
        set->data + lo + 1,
        (size_t)(set->len - lo - 1)
            * sizeof(long long));
    set->len -= 1;
}

static void seg_add(long long *mx,
        long long *lz, long long node,
        long long lo, long long hi,
        long long ql, long long qr,
        long long delta) {
    if (qr <= lo || hi <= ql) {
        return;
    }
    if (ql <= lo && hi <= qr) {
        mx[node] += delta;
        lz[node] += delta;
        return;
    }
    long long mid = (lo + hi) / 2;
    seg_add(mx, lz, node * 2, lo, mid,
        ql, qr, delta);
    seg_add(mx, lz, node * 2 + 1, mid, hi,
        ql, qr, delta);
    long long left = mx[node * 2];
    long long right = mx[node * 2 + 1];
    mx[node] = (left > right ? left : right)
        + lz[node];
}

static void bump(OccSet *occ, long long *mx,
        long long *lz, long long splits,
        long long value, long long delta) {
    OccSet *set = &occ[value];
    if (set->len >= 2) {
        long long first = set->data[0];
        long long last =
            set->data[set->len - 1];
        if (first < last) {
            seg_add(mx, lz, 1, 0, splits,
                first, last, delta);
        }
    }
}

/* Answers are folded into *check directly;
   the caller owns nums and queries. */
static void maximum_count(const long long *nums,
        long long n,
        const long long *queries,
        long long q, long long *check) {
    long long *a = malloc(
        (size_t)n * sizeof(long long));
    memcpy(a, nums,
        (size_t)n * sizeof(long long));
    long long maxv = 2;
    for (long long i = 0; i < n; i++) {
        if (a[i] > maxv) {
            maxv = a[i];
        }
    }
    for (long long i = 0; i < q; i++) {
        if (queries[2 * i + 1] > maxv) {
            maxv = queries[2 * i + 1];
        }
    }
    char *is_prime = malloc((size_t)maxv + 1);
    memset(is_prime, 1, (size_t)maxv + 1);
    is_prime[0] = 0;
    if (maxv >= 1) {
        is_prime[1] = 0;
    }
    for (long long i = 2; i * i <= maxv;
            i++) {
        if (is_prime[i]) {
            for (long long j = i * i;
                    j <= maxv; j += i) {
                is_prime[j] = 0;
            }
        }
    }
    OccSet *occ = calloc((size_t)maxv + 1,
        sizeof(OccSet));
    for (long long i = 0; i < n; i++) {
        if (a[i] >= 2 && is_prime[a[i]]) {
            occ_insert(&occ[a[i]], i);
        }
    }
    long long splits = n - 1;
    long long *mx = calloc(
        (size_t)(4 * splits + 4),
        sizeof(long long));
    long long *lz = calloc(
        (size_t)(4 * splits + 4),
        sizeof(long long));
    long long distinct = 0;
    for (long long v = 2; v <= maxv; v++) {
        if (is_prime[v] && occ[v].len > 0) {
            distinct += 1;
            bump(occ, mx, lz, splits, v, 1);
        }
    }
    for (long long qi = 0; qi < q; qi++) {
        long long idx = queries[2 * qi];
        long long val = queries[2 * qi + 1];
        long long old = a[idx];
        if (old != val) {
            if (old >= 2 && is_prime[old]) {
                bump(occ, mx, lz, splits,
                    old, -1);
                occ_remove(&occ[old], idx);
                if (occ[old].len == 0) {
                    distinct -= 1;
                } else {
                    bump(occ, mx, lz, splits,
                        old, 1);
                }
            }
            a[idx] = val;
            if (val >= 2 && is_prime[val]) {
                if (occ[val].len == 0) {
                    distinct += 1;
                } else {
                    bump(occ, mx, lz, splits,
                        val, -1);
                }
                occ_insert(&occ[val], idx);
                bump(occ, mx, lz, splits,
                    val, 1);
            }
        }
        *check = (*check * 131
            + distinct + mx[1]) % 1000000007;
    }
    for (long long v = 0; v <= maxv; v++) {
        free(occ[v].data);
    }
    free(occ);
    free(is_prime);
    free(mx);
    free(lz);
    free(a);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

static long long next_value(long long *seed) {
    long long hi = next_random(seed);
    long long lo = next_random(seed);
    return (hi * 32768 + lo) % 100000 + 1;
}

int main(void) {
    long long seed = 3569;
    long long check = 0;
    long long *nums = malloc(
        20000 * sizeof(long long));
    long long *queries = malloc(
        40000 * sizeof(long long));
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < 20000; i++) {
            nums[i] = next_value(&seed);
        }
        for (int i = 0; i < 20000; i++) {
            queries[2 * i] =
                next_random(&seed) % 20000;
            queries[2 * i + 1] =
                next_value(&seed);
        }
        maximum_count(nums, 20000,
            queries, 20000, &check);
    }
    printf("20 cases: checksum %lld\n",
        check);
    free(nums);
    free(queries);
    return 0;
}

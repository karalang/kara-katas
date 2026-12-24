// LeetCode #3414 bench -- C: the star arm (sort by
// start, suffix DP over exactly-k states with a
// binary-searched jump past each interval's end) on
// 6 queries from the LCG, each 50000 intervals (the
// constraint maximum) whose starts advance 1..1000 at
// a time, with length 1..100000 -- so each interval
// overlaps roughly its next two hundred neighbours --
// and weight 1..1000000, then reversed so the sort
// has work to do. The checksum folds in each answer
// list (its length, then each index, offset by one).
// Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long l, r, idx, w;
} Seg;

/* an index list of at most four, sorted ascending */
typedef struct {
    long long v[4];
    long long len;
} Pick;

static int seg_cmp(const void *a, const void *b) {
    const Seg *x = a;
    const Seg *y = b;
    if (x->l != y->l) {
        return x->l < y->l ? -1 : 1;
    }
    if (x->r != y->r) {
        return x->r < y->r ? -1 : 1;
    }
    if (x->idx != y->idx) {
        return x->idx < y->idx ? -1 : 1;
    }
    if (x->w != y->w) {
        return x->w < y->w ? -1 : 1;
    }
    return 0;
}

/* lexicographic: elementwise, a proper prefix is smaller */
static int pick_cmp(const Pick *a, const Pick *b) {
    long long m = a->len < b->len ? a->len : b->len;
    for (long long i = 0; i < m; i++) {
        if (a->v[i] != b->v[i]) {
            return a->v[i] < b->v[i] ? -1 : 1;
        }
    }
    if (a->len == b->len) {
        return 0;
    }
    return a->len < b->len ? -1 : 1;
}

static Pick insert_sorted(const Pick *list, long long x) {
    Pick out = *list;
    long long pos = 0;
    while (pos < out.len && out.v[pos] < x) {
        pos++;
    }
    for (long long i = out.len; i > pos; i--) {
        out.v[i] = out.v[i - 1];
    }
    out.v[pos] = x;
    out.len++;
    return out;
}

/* first index with starts[i] > r */
static long long upper_bound(const long long *starts, long long n,
                             long long r) {
    long long lo = 0, hi = n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (starts[mid] <= r) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static Pick maximum_weight(const Seg *intervals, long long n) {
    Seg *seg = malloc(n * sizeof(Seg));
    for (long long i = 0; i < n; i++) {
        seg[i] = intervals[i];
        seg[i].idx = i;
    }
    qsort(seg, n, sizeof(Seg), seg_cmp);
    long long *starts = malloc(n * sizeof(long long));
    for (long long i = 0; i < n; i++) {
        starts[i] = seg[i].l;
    }
    /* flat states: index i * 5 + k */
    long long *score = malloc((n + 1) * 5 * sizeof(long long));
    Pick *pick = calloc((n + 1) * 5, sizeof(Pick));
    for (long long i = 0; i < (n + 1) * 5; i++) {
        score[i] = -1;
    }
    for (long long i = 0; i <= n; i++) {
        score[i * 5] = 0;
    }
    for (long long i = n - 1; i >= 0; i--) {
        long long nxt = upper_bound(starts, n, seg[i].r);
        for (long long k = 1; k <= 4; k++) {
            long long best = score[(i + 1) * 5 + k];
            Pick best_pick = pick[(i + 1) * 5 + k];
            long long sub = score[nxt * 5 + k - 1];
            if (sub >= 0) {
                long long cand = sub + seg[i].w;
                Pick cand_pick =
                    insert_sorted(&pick[nxt * 5 + k - 1], seg[i].idx);
                if (cand > best ||
                    (cand == best && pick_cmp(&cand_pick, &best_pick) < 0)) {
                    best = cand;
                    best_pick = cand_pick;
                }
            }
            score[i * 5 + k] = best;
            pick[i * 5 + k] = best_pick;
        }
    }
    Pick ans = {0};
    long long ans_score = -1;
    for (long long k = 0; k <= 4; k++) {
        if (score[k] > ans_score ||
            (score[k] == ans_score && pick_cmp(&pick[k], &ans) < 0)) {
            ans_score = score[k];
            ans = pick[k];
        }
    }
    free(seg);
    free(starts);
    free(score);
    free(pick);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3414;
    long long check = 0;
    Seg *intervals = malloc(50000 * sizeof(Seg));
    for (int q = 0; q < 6; q++) {
        long long x = 1;
        for (int i = 0; i < 50000; i++) {
            long long len = 1 + next_random(&seed) % 100000;
            long long w = 1 + next_random(&seed) % 1000000;
            long long gap = 1 + next_random(&seed) % 1000;
            intervals[i].l = x;
            intervals[i].r = x + len - 1;
            intervals[i].idx = i;
            intervals[i].w = w;
            x += gap;
        }
        for (int i = 0; i < 25000; i++) {
            Seg tmp = intervals[i];
            intervals[i] = intervals[49999 - i];
            intervals[49999 - i] = tmp;
        }
        Pick ans = maximum_weight(intervals, 50000);
        check = (check * 131 + ans.len + 1) % 1000000007;
        for (long long i = 0; i < ans.len; i++) {
            check = (check * 131 + ans.v[i] + 1) % 1000000007;
        }
    }
    free(intervals);
    printf("6 queries: checksum %lld\n", check);
    return 0;
}

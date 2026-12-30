/*
 * Bench for LeetCode #3695: the star arm on
 * 200 cases generated in the loop. The LCG
 * seeded 3695 -- state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536 --
 * continues across cases, and each case has
 * n = 2000 values in 1..1000000000, each from
 * two draws as 1 + (hi * 32768 + lo) %
 * 1000000000, then 2000 swap pairs with
 * endpoints uniform in 0..1999, so the swap
 * graph has one giant component plus
 * singletons and small components. Each case
 * union-finds the components, sorts the
 * (root, value) pairs, and scans the segments
 * adding each component's largest
 * even-position-count values and subtracting
 * the rest; generation is inside the timed
 * region for every implementation. The sink
 * folds each answer as fold(check, answer),
 * where fold(check, v) = (check * 131 +
 * ((v % 1000000007) + 1000000007) %
 * 1000000007) % 1000000007 -- the inner
 * normalization keeps negative answers
 * folding identically in every mirror -- and
 * prints "200 cases: checksum N".
 *
 * The C mirror keeps the case in fixed
 * buffers sized for the workload and sorts
 * the pairs with qsort, where the other
 * mirrors spell the vectors their own way;
 * the union-find and segment scan are the
 * same.
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define N 2000
#define M 2000

static i64 nums[N];
static i64 swap_u[M];
static i64 swap_v[M];
static i64 parent[N];
static i64 comp_size[N];
static i64 even_cnt[N];

typedef struct {
    i64 root;
    i64 value;
} Pair;

static Pair pairs[N];

static i64 find_root(i64 x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static int pair_cmp(const void *a, const void *b) {
    const Pair *pa = (const Pair *)a;
    const Pair *pb = (const Pair *)b;
    if (pa->root != pb->root)
        return pa->root < pb->root ? -1 : 1;
    if (pa->value != pb->value)
        return pa->value < pb->value ? -1 : 1;
    return 0;
}

static i64 max_alt_sum(i64 n, i64 m) {
    if (n == 0) return 0;
    for (i64 i = 0; i < n; i++) {
        parent[i] = i;
        comp_size[i] = 1;
        even_cnt[i] = 0;
    }
    for (i64 i = 0; i < m; i++) {
        i64 u = swap_u[i];
        i64 v = swap_v[i];
        if (u >= 0 && u < n && v >= 0 && v < n) {
            i64 ru = find_root(u);
            i64 rv = find_root(v);
            if (ru != rv) {
                if (comp_size[ru] < comp_size[rv]) {
                    i64 t = ru;
                    ru = rv;
                    rv = t;
                }
                parent[rv] = ru;
                comp_size[ru] += comp_size[rv];
            }
        }
    }
    for (i64 i = 0; i < n; i++) {
        i64 r = find_root(i);
        if (i % 2 == 0) even_cnt[r] += 1;
        pairs[i].root = r;
        pairs[i].value = nums[i];
    }
    qsort(pairs, (size_t)n, sizeof(Pair),
        pair_cmp);
    i64 ans = 0;
    i64 i = 0;
    while (i < n) {
        i64 j = i;
        while (j < n
                && pairs[j].root == pairs[i].root) {
            j++;
        }
        i64 threshold = j - even_cnt[pairs[i].root];
        for (i64 k = i; k < j; k++) {
            if (k >= threshold) {
                ans += pairs[k].value;
            } else {
                ans -= pairs[k].value;
            }
        }
        i = j;
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3695;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        for (i64 i = 0; i < N; i++) {
            i64 hi = next_random(&state);
            i64 lo = next_random(&state);
            nums[i] = 1 + (hi * 32768 + lo)
                % 1000000000;
        }
        for (i64 i = 0; i < M; i++) {
            swap_u[i] = next_random(&state) % N;
            swap_v[i] = next_random(&state) % N;
        }
        i64 ans = max_alt_sum(N, M);
        check = (check * 131
            + ((ans % 1000000007) + 1000000007)
                % 1000000007)
            % 1000000007;
    }
    printf("200 cases: checksum %lld\n", check);
    return 0;
}

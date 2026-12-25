/* Bench for LeetCode #3575: the star arm on
 * 40 cases of n = 500, generated in the
 * loop from the LCG (seed 3575, continuing
 * across cases): each value combines two
 * draws as 1 + (hi * 32768 + lo) % 10000,
 * then par[i] is one draw modulo i, a
 * random recursive tree. Values are capped
 * at four digits on purpose: near 10^9
 * almost every value has a repeated digit
 * or a nine-digit mask, the DP maps stay
 * under a dozen entries, and the bench
 * would measure generation rather than
 * merging; at four digits the maps grow to
 * several hundred entries and the small-to-
 * large merges do the work. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + got %
 * 1000000007) % 1000000007 and prints "40
 * cases: checksum N". */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

/* The mask -> best-sum map as parallel arrays
 * with a position index over the 1024 masks,
 * so updates are O(1). */
typedef struct {
    i64 masks[1024];
    i64 sums[1024];
    int pos[1024];
    int len;
} Map;

static Map *map_new(void) {
    Map *m = malloc(sizeof(Map));
    memset(m->pos, -1, sizeof(m->pos));
    m->len = 0;
    return m;
}

static void map_put(Map *m, i64 mask, i64 sum) {
    int p = m->pos[mask];
    if (p < 0) {
        p = m->len++;
        m->pos[mask] = p;
        m->masks[p] = mask;
        m->sums[p] = sum;
    } else if (sum > m->sums[p]) {
        m->sums[p] = sum;
    }
}

static i64 digit_mask(i64 v) {
    i64 m = 0;
    while (v > 0) {
        i64 d = v % 10;
        if ((m >> d) & 1) {
            return -1;
        }
        m |= 1LL << d;
        v /= 10;
    }
    return m;
}

static void merge_maps(Map *base, const Map *other) {
    i64 snap_masks[1024];
    i64 snap_sums[1024];
    int snap_len = base->len;
    memcpy(snap_masks, base->masks,
           sizeof(i64) * (size_t)snap_len);
    memcpy(snap_sums, base->sums,
           sizeof(i64) * (size_t)snap_len);
    for (int i = 0; i < snap_len; i++) {
        for (int j = 0; j < other->len; j++) {
            if ((snap_masks[i] & other->masks[j]) == 0) {
                map_put(base,
                        snap_masks[i] | other->masks[j],
                        snap_sums[i] + other->sums[j]);
            }
        }
    }
}

static i64 g_vals[500];
static int g_ch[500][500];
static int g_chn[500];

static Map *dfs(int u, i64 *total) {
    Map *base = map_new();
    map_put(base, 0, 0);
    int have = 0;
    for (int i = 0; i < g_chn[u]; i++) {
        Map *child = dfs(g_ch[u][i], total);
        if (!have) {
            free(base);
            base = child;
            have = 1;
        } else if (child->len > base->len) {
            merge_maps(child, base);
            free(base);
            base = child;
        } else {
            merge_maps(base, child);
            free(child);
        }
    }
    i64 m = digit_mask(g_vals[u]);
    if (m >= 0) {
        i64 snap_masks[1024];
        i64 snap_sums[1024];
        int snap_len = base->len;
        memcpy(snap_masks, base->masks,
               sizeof(i64) * (size_t)snap_len);
        memcpy(snap_sums, base->sums,
               sizeof(i64) * (size_t)snap_len);
        for (int i = 0; i < snap_len; i++) {
            if ((snap_masks[i] & m) == 0) {
                map_put(base, snap_masks[i] | m,
                        snap_sums[i] + g_vals[u]);
            }
        }
    }
    i64 best = 0;
    for (int i = 0; i < base->len; i++) {
        if (base->sums[i] > best) {
            best = base->sums[i];
        }
    }
    *total = (*total + best) % 1000000007LL;
    return base;
}

static i64 max_good_subtree_score(const i64 *vals,
                                  const i64 *par,
                                  int n) {
    for (int i = 0; i < n; i++) {
        g_vals[i] = vals[i];
        g_chn[i] = 0;
    }
    for (int i = 1; i < n; i++) {
        int p = (int)par[i];
        g_ch[p][g_chn[p]++] = i;
    }
    i64 total = 0;
    Map *root = dfs(0, &total);
    free(root);
    return total;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3575;
    i64 check = 0;
    i64 vals[500];
    i64 par[500];
    for (int c = 0; c < 40; c++) {
        for (int i = 0; i < 500; i++) {
            i64 hi = next_random(&seed);
            i64 lo = next_random(&seed);
            vals[i] = 1 + (hi * 32768 + lo) % 10000;
        }
        par[0] = -1;
        for (int i = 1; i < 500; i++) {
            par[i] = next_random(&seed) % i;
        }
        i64 got = max_good_subtree_score(vals, par, 500);
        check = (check * 131 + got % 1000000007LL)
            % 1000000007LL;
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

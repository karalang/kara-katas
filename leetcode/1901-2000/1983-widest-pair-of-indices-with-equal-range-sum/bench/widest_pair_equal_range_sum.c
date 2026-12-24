// LeetCode #1983 bench -- C: the star arm (prefix difference, first occurrence in a map) on
// 100 rounds of 50000-element biased binary pairs from the LCG:
// each step's difference is +1 twice as often as -1, so the prefix
// difference drifts and visits O(n) distinct values -- a fair-coin
// pair would keep it within O(sqrt(n)) values and the map would
// stay tiny, measuring hits on a handful of keys instead of
// first-occurrence inserts and probes over a growing map.
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

// an open-addressing map from prefix difference to first index,
// grown by doubling past 70% load, probed the same way the other
// mirrors probe theirs: a lookup, and an insert only on a miss
typedef struct {
    long long *keys;
    long long *vals;
    unsigned char *used;
    size_t cap;
    size_t len;
} Map;

static size_t map_hash(long long key) {
    unsigned long long x = (unsigned long long)(key + 1000003);
    x *= 11400714819323198485ull;
    return (size_t)(x >> 32);
}

static void map_init(Map *m) {
    m->cap = 1024;
    m->len = 0;
    m->keys = malloc(m->cap * sizeof(long long));
    m->vals = malloc(m->cap * sizeof(long long));
    m->used = calloc(m->cap, 1);
    if (!m->keys || !m->vals || !m->used) exit(1);
}

static void map_free(Map *m) {
    free(m->keys);
    free(m->vals);
    free(m->used);
}

static bool map_get(const Map *m, long long key, long long *out) {
    size_t slot = map_hash(key) & (m->cap - 1);
    while (m->used[slot]) {
        if (m->keys[slot] == key) {
            *out = m->vals[slot];
            return true;
        }
        slot = (slot + 1) & (m->cap - 1);
    }
    return false;
}

static void map_insert(Map *m, long long key, long long val) {
    if ((m->len + 1) * 10 > m->cap * 7) {
        Map grown;
        grown.cap = m->cap * 2;
        grown.len = 0;
        grown.keys = malloc(grown.cap * sizeof(long long));
        grown.vals = malloc(grown.cap * sizeof(long long));
        grown.used = calloc(grown.cap, 1);
        if (!grown.keys || !grown.vals || !grown.used) exit(1);
        for (size_t i = 0; i < m->cap; i++) {
            if (m->used[i]) map_insert(&grown, m->keys[i], m->vals[i]);
        }
        map_free(m);
        *m = grown;
    }
    size_t slot = map_hash(key) & (m->cap - 1);
    while (m->used[slot]) {
        if (m->keys[slot] == key) {
            m->vals[slot] = val;
            return;
        }
        slot = (slot + 1) & (m->cap - 1);
    }
    m->used[slot] = 1;
    m->keys[slot] = key;
    m->vals[slot] = val;
    m->len++;
}

static long long widest_pair_equal_range_sum(const long long *nums1,
                                            const long long *nums2,
                                            long long n) {
    Map first;
    map_init(&first);
    map_insert(&first, 0, -1);
    long long diff = 0;
    long long best = 0;
    for (long long i = 0; i < n; i++) {
        diff += nums1[i] - nums2[i];
        long long j;
        if (map_get(&first, diff, &j)) {
            if (i - j > best) best = i - j;
        } else {
            map_insert(&first, diff, i);
        }
    }
    map_free(&first);
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long n = 50000;
    long long *nums1 = malloc((size_t)n * sizeof(long long));
    long long *nums2 = malloc((size_t)n * sizeof(long long));
    if (!nums1 || !nums2) return 1;
    long long seed = 1983;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (long long i = 0; i < n; i++) {
            if (next_random(&seed) % 3 == 0) {
                nums1[i] = 0;
                nums2[i] = 1;
            } else {
                nums1[i] = 1;
                nums2[i] = 0;
            }
        }
        long long got = widest_pair_equal_range_sum(nums1, nums2, n);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums1);
    free(nums2);
    printf("100 rounds of 50000 biased pairs: checksum %lld\n", check);
    return 0;
}

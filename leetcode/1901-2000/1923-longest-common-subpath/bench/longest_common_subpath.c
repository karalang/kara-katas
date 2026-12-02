// LeetCode #1923: Longest Common Subpath -- bench: the ★ arm over 20
// inputs of 4 paths of 25000 cities built once, 30 calls
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define BASE1 100003LL
#define MOD1 1000000007LL
#define BASE2 100019LL
#define MOD2 998244353LL

// C has no set: an open-addressing table of keys, linear probing, sized
// to twice the keys it may hold; a key is never -1
typedef struct { int64_t *slot; int64_t mask; int64_t count; } Set;

static uint64_t mix(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33;
    x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33;
    return x;
}

static void set_init(Set *s, int64_t want) {
    int64_t cap = 16;
    while (cap < 2 * want) cap *= 2;
    s->slot = malloc(cap * sizeof(int64_t));
    memset(s->slot, 0xff, cap * sizeof(int64_t));
    s->mask = cap - 1;
    s->count = 0;
}

static int set_contains(const Set *s, int64_t key) {
    for (int64_t i = mix(key) & s->mask;; i = (i + 1) & s->mask) {
        if (s->slot[i] == key) return 1;
        if (s->slot[i] == -1) return 0;
    }
}

static void set_insert(Set *s, int64_t key) {
    for (int64_t i = mix(key) & s->mask;; i = (i + 1) & s->mask) {
        if (s->slot[i] == key) return;
        if (s->slot[i] == -1) { s->slot[i] = key; s->count++; return; }
    }
}

static int64_t window_keys(const int64_t *path, int64_t n, int64_t len, int64_t *keys) {
    int64_t h1 = 0, h2 = 0, top1 = 1, top2 = 1, k = 0;
    for (int64_t i = 0; i < len; i++) { top1 = top1 * BASE1 % MOD1; top2 = top2 * BASE2 % MOD2; }
    for (int64_t i = 0; i < n; i++) {
        h1 = (h1 * BASE1 + path[i] + 1) % MOD1;
        h2 = (h2 * BASE2 + path[i] + 1) % MOD2;
        if (i >= len) {
            h1 = ((h1 - (path[i - len] + 1) * top1) % MOD1 + MOD1) % MOD1;
            h2 = ((h2 - (path[i - len] + 1) * top2) % MOD2 + MOD2) % MOD2;
        }
        if (i + 1 >= len) keys[k++] = h1 * MOD2 + h2;
    }
    return k;
}

static int shared(int64_t **paths, const int64_t *lens, int64_t m, int64_t len) {
    int64_t *keys = malloc(lens[0] * sizeof(int64_t));
    int64_t k = window_keys(paths[0], lens[0], len, keys);
    Set common;
    set_init(&common, k);
    for (int64_t i = 0; i < k; i++) set_insert(&common, keys[i]);
    free(keys);
    int ok = 1;
    for (int64_t p = 1; p < m && ok; p++) {
        keys = malloc(lens[p] * sizeof(int64_t));
        k = window_keys(paths[p], lens[p], len, keys);
        Set next;
        set_init(&next, k);
        for (int64_t i = 0; i < k; i++)
            if (set_contains(&common, keys[i])) set_insert(&next, keys[i]);
        free(keys);
        free(common.slot);
        common = next;
        if (common.count == 0) ok = 0;
    }
    free(common.slot);
    return ok;
}

static int64_t longest_common_subpath(int64_t **paths, const int64_t *lens, int64_t m) {
    int64_t low = 0, high = lens[0];
    for (int64_t p = 1; p < m; p++) if (lens[p] < high) high = lens[p];
    while (low < high) {
        int64_t mid = (low + high + 1) / 2;
        if (shared(paths, lens, m, mid)) low = mid; else high = mid - 1;
    }
    return low;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t *walk(int64_t *seed, int64_t len, int64_t low, int64_t count) {
    int64_t *p = malloc(len * sizeof(int64_t));
    int64_t city = next_random(seed) % count;
    for (int64_t i = 0; i < len; i++) {
        p[i] = low + city;
        city = (city + 1 + next_random(seed) % (count - 1)) % count;
    }
    return p;
}

int main(void) {
    int64_t seed = 1923;
    int64_t *inputs[20][4];
    int64_t lens[4] = {25000, 25000, 25000, 25000};
    for (int t = 0; t < 20; t++) {
        int64_t planted = 100 + next_random(&seed) % 2000;
        int64_t *stretch = walk(&seed, planted, 50000, 50000);
        for (int q = 0; q < 4; q++) {
            int64_t *p = walk(&seed, 25000, 0, 50000);
            int64_t at = next_random(&seed) % (25000 - planted);
            for (int64_t k = 0; k < planted; k++) p[at + k] = stretch[k];
            inputs[t][q] = p;
        }
        free(stretch);
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 30; i++) {
        int64_t got = longest_common_subpath(inputs[(check + i) % 20], lens, 4);
        check = (check * 31 + got) % 1000000007;
    }
    printf("30 calls: checksum %lld\n", (long long)check);
    for (int t = 0; t < 20; t++) for (int q = 0; q < 4; q++) free(inputs[t][q]);
    return 0;
}

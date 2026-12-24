/* LeetCode #2524 bench -- C: the star arm (sliding window,
   frequency map, cached incremental powers) on 20 random
   cases from the LCG: 1..32768 elements each, k 1..1024
   (capped at n), values 1..64 so frequencies run high and
   the power cache is exercised. The two maps are small
   open-addressing hash tables keyed by i64; the power cache
   packs (value, frequency) into one key as (x << 20) | f,
   which is unique within the constraints (x <= 10^6,
   f <= 10^5 < 2^20). The array lives in a fixed buffer
   where the others allocate a vector per case. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

typedef struct {
    long long *keys;
    long long *vals;
    unsigned char *used;
    long long cap;   /* power of two */
    long long size;
} Map;

static unsigned long long hash64(long long x) {
    unsigned long long h = (unsigned long long)x * 0x9E3779B97F4A7C15ULL;
    return h ^ (h >> 32);
}

static void map_init(Map *m) {
    m->cap = 64;
    m->size = 0;
    m->keys = malloc(sizeof(long long) * (size_t)m->cap);
    m->vals = malloc(sizeof(long long) * (size_t)m->cap);
    m->used = calloc((size_t)m->cap, 1);
}

static void map_free(Map *m) {
    free(m->keys);
    free(m->vals);
    free(m->used);
}

static void map_put(Map *m, long long key, long long val);

static void map_grow(Map *m) {
    Map bigger;
    bigger.cap = m->cap * 2;
    bigger.size = 0;
    bigger.keys = malloc(sizeof(long long) * (size_t)bigger.cap);
    bigger.vals = malloc(sizeof(long long) * (size_t)bigger.cap);
    bigger.used = calloc((size_t)bigger.cap, 1);
    for (long long i = 0; i < m->cap; i++) {
        if (m->used[i]) {
            map_put(&bigger, m->keys[i], m->vals[i]);
        }
    }
    map_free(m);
    *m = bigger;
}

static void map_put(Map *m, long long key, long long val) {
    if ((m->size + 1) * 10 >= m->cap * 7) {
        map_grow(m);
    }
    long long mask = m->cap - 1;
    long long i = (long long)hash64(key) & mask;
    while (m->used[i] && m->keys[i] != key) {
        i = (i + 1) & mask;
    }
    if (!m->used[i]) {
        m->used[i] = 1;
        m->keys[i] = key;
        m->size += 1;
    }
    m->vals[i] = val;
}

/* returns 1 and sets *out when the key is present */
static int map_get(Map *m, long long key, long long *out) {
    long long mask = m->cap - 1;
    long long i = (long long)hash64(key) & mask;
    while (m->used[i]) {
        if (m->keys[i] == key) {
            *out = m->vals[i];
            return 1;
        }
        i = (i + 1) & mask;
    }
    return 0;
}

static long long pow_cached(Map *cache, long long x, long long f) {
    if (f == 0) {
        return 1;
    }
    long long key = (x << 20) | f;
    long long v;
    if (map_get(cache, key, &v)) {
        return v;
    }
    v = pow_cached(cache, x, f - 1) * (x % MOD) % MOD;
    map_put(cache, key, v);
    return v;
}

static long long contribution(Map *cache, long long x, long long f) {
    return f == 0 ? 0 : pow_cached(cache, x, f);
}

static long long bump(Map *freq, Map *cache, long long score,
                      long long x, long long delta) {
    long long old = 0;
    map_get(freq, x, &old);
    long long new_freq = old + delta;
    map_put(freq, x, new_freq);
    long long before = contribution(cache, x, old);
    long long after = contribution(cache, x, new_freq);
    long long s = score - before + after;
    if (s < 0) {
        s += MOD;
    }
    if (s >= MOD) {
        s -= MOD;
    }
    return s;
}

static long long max_frequency_score(const long long *nums, long long n,
                                     long long k) {
    if (k <= 0 || k > n) {
        return 0;
    }
    Map freq, cache;
    map_init(&freq);
    map_init(&cache);
    long long score = 0;
    for (long long i = 0; i < k; i++) {
        score = bump(&freq, &cache, score, nums[i], 1);
    }
    long long ans = score;
    for (long long i = k; i < n; i++) {
        long long leaving = nums[i - k];
        long long entering = nums[i];
        if (leaving != entering) {
            score = bump(&freq, &cache, score, leaving, -1);
            score = bump(&freq, &cache, score, entering, 1);
        }
        if (score > ans) {
            ans = score;
        }
    }
    map_free(&freq);
    map_free(&cache);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2524;
    long long check = 0;
    static long long nums[32768];
    for (int c = 0; c < 20; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        long long k = 1 + next_random(&seed) % 1024;
        if (k > n) {
            k = n;
        }
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 64;
        }
        long long got = max_frequency_score(nums, n, k);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}

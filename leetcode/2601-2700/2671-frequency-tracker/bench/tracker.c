// LeetCode #2671: Frequency Tracker -- the ★ arm in C, benched: a hash map
// of each number's count, open addressing with linear probing as C has no
// map of its own, and an array of how many numbers have each count; the
// same workload as tracker.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define SLOTS (1 << 17)

typedef struct {
    int64_t keys[SLOTS];
    int64_t vals[SLOTS];
    char used[SLOTS];
    int64_t *having;
    int64_t having_len, having_cap;
} FrequencyTracker;

static uint64_t mix(uint64_t x) {
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return x;
}

static int64_t *slot(FrequencyTracker *t, int64_t key) {
    uint64_t i = mix((uint64_t)key) & (SLOTS - 1);
    while (t->used[i] && t->keys[i] != key) i = (i + 1) & (SLOTS - 1);
    if (!t->used[i]) {
        t->used[i] = 1;
        t->keys[i] = key;
        t->vals[i] = 0;
    }
    return &t->vals[i];
}

static void add(FrequencyTracker *t, int64_t number) {
    int64_t *c = slot(t, number);
    if (*c > 0) t->having[*c]--;
    if (*c + 1 == t->having_len) {
        if (t->having_len == t->having_cap) {
            t->having_cap *= 2;
            t->having = realloc(t->having, sizeof(int64_t) * t->having_cap);
        }
        t->having[t->having_len++] = 0;
    }
    t->having[*c + 1]++;
    *c += 1;
}

static void delete_one(FrequencyTracker *t, int64_t number) {
    int64_t *c = slot(t, number);
    if (*c == 0) return;
    t->having[*c]--;
    if (*c > 1) t->having[*c - 1]++;
    *c -= 1;
}

static int has_frequency(const FrequencyTracker *t, int64_t frequency) {
    return frequency < t->having_len && t->having[frequency] > 0;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 2671;
    int64_t *pool = malloc(sizeof(int64_t) * 50000);
    for (int i = 0; i < 50000; i++) {
        int64_t a = next_random(&seed);
        int64_t b = next_random(&seed);
        pool[i] = (a * 32768 + b) % 100000 + 1;
    }
    FrequencyTracker *t = calloc(1, sizeof(FrequencyTracker));
    t->having_cap = 16;
    t->having = calloc(t->having_cap, sizeof(int64_t));
    t->having_len = 1;
    int64_t check = 0;
    for (int64_t step = 0; step < 10000000; step++) {
        int64_t kind = next_random(&seed) % 4;
        if (kind == 3) {
            int64_t f = next_random(&seed) % 40 + 1;
            int64_t answer = has_frequency(t, f) ? 2 : 1;
            check = (check * 1009 + answer + step % 7) % 1000000007;
        } else {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            int64_t number = pool[(a * 32768 + b) % 50000];
            if (kind == 2)
                delete_one(t, number);
            else
                add(t, number);
        }
    }
    printf("10000000 operations on 50000 numbers: checksum %lld\n", (long long)check);
    free(t->having);
    free(t);
    free(pool);
    return 0;
}

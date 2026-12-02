// LeetCode #3020: Find the Maximum Number of Elements in Subset -- the
// bench twin of subset.kara: counts in a hash table (open addressing,
// written out, as C has none), and from each value above 1 the chain
// squared while two copies are there; the 1s any odd number.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *keys, *vals;
    int64_t cap;
} table;

static uint64_t mix(int64_t k) {
    uint64_t x = (uint64_t)k;
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return x;
}

static void bump(table *t, int64_t k) {
    uint64_t i = mix(k) & (uint64_t)(t->cap - 1);
    while (t->keys[i] != 0 && t->keys[i] != k) i = (i + 1) & (uint64_t)(t->cap - 1);
    t->keys[i] = k;
    t->vals[i] += 1;
}

static int64_t get(table *t, int64_t k) {
    uint64_t i = mix(k) & (uint64_t)(t->cap - 1);
    while (t->keys[i] != 0) {
        if (t->keys[i] == k) return t->vals[i];
        i = (i + 1) & (uint64_t)(t->cap - 1);
    }
    return 0;
}

static int64_t maximum_length(const int64_t *nums, int64_t n) {
    table t;
    t.cap = 1;
    while (t.cap < 2 * n) t.cap <<= 1;
    t.keys = calloc(t.cap, sizeof(int64_t));
    t.vals = calloc(t.cap, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) bump(&t, nums[i]);
    int64_t ones = get(&t, 1);
    int64_t best = ones % 2 == 1 ? ones : ones - 1;
    if (best < 1) best = 1;
    for (int64_t s = 0; s < t.cap; s++) {
        int64_t x = t.keys[s];
        if (x == 0 || x == 1) continue;
        int64_t size = 0, v = x;
        for (;;) {
            int64_t c = get(&t, v);
            if (c == 0) {
                size -= 1;
                break;
            }
            if (c == 1 || v > 1000000000 / v) {
                size += 1;
                break;
            }
            size += 2;
            v = v * v;
        }
        if (size > best) best = size;
    }
    free(t.keys);
    free(t.vals);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 50, n = 100000, rounds = 3;
    int64_t seed = 3020;
    int64_t *cases = malloc(count * n * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++) {
            int64_t base = 1 + next_random(&seed) % 2000;
            cases[c * n + i] = next_random(&seed) % 4 == 0 ? base * base : base;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + maximum_length(cases + c * n, n) + round) % 1000000007;
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

// LeetCode #3041: Maximize Consecutive Elements in an Array After
// Modification -- the bench twin of chain.kara: the values sorted, then
// for each value a, the run ending at a + 1 by raising it extends the
// run ending at a, and the run ending at a by keeping it extends the
// run ending at a - 1, a + 1 first. Runs kept in an open-addressing
// hash table, as C has no map of its own.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t *keys, *vals;
    uint8_t *used;
    size_t cap;
} Map;

static size_t slot(const Map *m, int64_t k) {
    uint64_t h = (uint64_t)k * 0x9E3779B97F4A7C15ULL;
    size_t i = (size_t)(h >> 20) & (m->cap - 1);
    while (m->used[i] && m->keys[i] != k)
        i = (i + 1) & (m->cap - 1);
    return i;
}

static int64_t map_get(const Map *m, int64_t k) {
    size_t i = slot(m, k);
    return m->used[i] ? m->vals[i] : 0;
}

static void map_put(Map *m, int64_t k, int64_t v) {
    size_t i = slot(m, k);
    m->used[i] = 1;
    m->keys[i] = k;
    m->vals[i] = v;
}

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t max_selected_elements(const int64_t *nums, size_t n) {
    int64_t *sorted = malloc(n * sizeof(int64_t));
    memcpy(sorted, nums, n * sizeof(int64_t));
    qsort(sorted, n, sizeof(int64_t), cmp_i64);
    Map m;
    m.cap = 1;
    while (m.cap < 4 * n)
        m.cap <<= 1;
    m.keys = malloc(m.cap * sizeof(int64_t));
    m.vals = malloc(m.cap * sizeof(int64_t));
    m.used = calloc(m.cap, 1);
    int64_t best = 0;
    for (size_t i = 0; i < n; i++) {
        int64_t a = sorted[i];
        int64_t raised = map_get(&m, a) + 1;
        map_put(&m, a + 1, raised);
        int64_t kept = map_get(&m, a - 1) + 1;
        map_put(&m, a, kept);
        if (raised > best)
            best = raised;
        if (kept > best)
            best = kept;
    }
    free(sorted);
    free(m.keys);
    free(m.vals);
    free(m.used);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 50, SIZE = 100000 };
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * SIZE);
    int64_t seed = 3041;
    for (size_t i = 0; i < (size_t)COUNT * SIZE; i++)
        cases[i] = 1 + next_random(&seed) % 150000;
    int64_t check = 0;
    for (int c = 0; c < COUNT; c++)
        check = (check * 31 + max_selected_elements(cases + (size_t)c * SIZE, SIZE)) % 1000000007;
    printf("%d arrays of %d values: checksum %lld\n", COUNT, SIZE, (long long)check);
    free(cases);
    return 0;
}

// LeetCode #3026: Maximum Good Subarray Sum -- the bench twin of
// good.kara: prefix sums, and a hash map from each value to the least
// prefix sum met just before it. C has no map, so this one is open
// addressing with linear probing, sized to a power of two at least
// twice the array, built afresh on each call as the other languages'
// maps are.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *keys, *vals;
    char *used;
    uint64_t mask;
} Map;

static uint64_t mix(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    return h ^ (h >> 29);
}

static int64_t *map_slot(Map *m, int64_t key, int insert) {
    uint64_t i = mix(key) & m->mask;
    while (m->used[i]) {
        if (m->keys[i] == key)
            return &m->vals[i];
        i = (i + 1) & m->mask;
    }
    if (!insert)
        return NULL;
    m->used[i] = 1;
    m->keys[i] = key;
    return &m->vals[i];
}

static int64_t maximum_subarray_sum(const int64_t *nums, int64_t n, int64_t k) {
    uint64_t cap = 1;
    while (cap < (uint64_t)(2 * n))
        cap <<= 1;
    Map least = {malloc(cap * sizeof(int64_t)), malloc(cap * sizeof(int64_t)), calloc(cap, 1), cap - 1};
    int64_t prefix = 0, best = 0;
    int found = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        int64_t before = prefix;
        int64_t *p = map_slot(&least, x, 0);
        if (p == NULL)
            *map_slot(&least, x, 1) = before;
        else if (*p > before)
            *p = before;
        prefix += x;
        int64_t starts[2] = {x - k, x + k};
        for (int s = 0; s < 2; s++) {
            int64_t *q = map_slot(&least, starts[s], 0);
            if (q != NULL) {
                int64_t sum = prefix - *q;
                if (!found || sum > best) {
                    best = sum;
                    found = 1;
                }
            }
        }
    }
    free(least.keys);
    free(least.vals);
    free(least.used);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 20, n = 100000, rounds = 5;
    int64_t seed = 3026;
    int64_t *nums = malloc(count * n * sizeof(int64_t)), ks[20];
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++)
            nums[c * n + i] = (next_random(&seed) % 20001 - 10000) * 50000;
        int64_t a = next_random(&seed) % n;
        int64_t b = next_random(&seed) % n;
        int64_t gap = llabs(nums[c * n + a] - nums[c * n + b]);
        ks[c] = gap == 0 ? 1 : gap;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = ((check * 31 + maximum_subarray_sum(nums + c * n, n, ks[c]) + round) % 1000000007 + 1000000007) % 1000000007;
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(nums);
    return 0;
}

// LeetCode #3375 -- the bench in C, the ★ arm: a value below k means it
// cannot be done; otherwise every distinct value above k takes one
// operation, so the answer is how many there are, counted in a hash set of
// its own (open addressing, grown at half full, as a set grows), made and
// freed each call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *keys;
    char *used;
    int64_t cap, len;
} Set;

static uint64_t mix(int64_t x) {
    uint64_t h = (uint64_t)x * 0x9E3779B97F4A7C15ull;
    return h ^ (h >> 29);
}

static void set_init(Set *s, int64_t cap) {
    s->cap = cap;
    s->len = 0;
    s->keys = malloc(cap * sizeof(int64_t));
    s->used = calloc(cap, 1);
}

static void set_insert(Set *s, int64_t key);

static void set_grow(Set *s) {
    Set bigger;
    set_init(&bigger, s->cap * 2);
    for (int64_t i = 0; i < s->cap; i++)
        if (s->used[i]) set_insert(&bigger, s->keys[i]);
    free(s->keys);
    free(s->used);
    *s = bigger;
}

static void set_insert(Set *s, int64_t key) {
    if (2 * (s->len + 1) > s->cap) set_grow(s);
    int64_t i = (int64_t)(mix(key) & (uint64_t)(s->cap - 1));
    while (s->used[i]) {
        if (s->keys[i] == key) return;
        i = (i + 1) & (s->cap - 1);
    }
    s->used[i] = 1;
    s->keys[i] = key;
    s->len++;
}

static int64_t min_operations(const int64_t *nums, int64_t n, int64_t k) {
    for (int64_t i = 0; i < n; i++)
        if (nums[i] < k) return -1;
    Set above;
    set_init(&above, 8);
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > k) set_insert(&above, nums[i]);
    int64_t len = above.len;
    free(above.keys);
    free(above.used);
    return len;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 100 values from 51 to 100, the constraints' most, drawn once; then
    // 1000000 rounds, the r-th setting one value anew from 51 to 100 and
    // answering with k = 1 + r % 50, or 50 more than that half the time,
    // when most rounds answer -1
    int64_t seed = 3375;
    int64_t nums[100];
    for (int i = 0; i < 100; i++) nums[i] = 51 + next_random(&seed) % 50;
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 1000000; r++) {
        nums[r % 100] = 51 + next_random(&seed) % 50;
        int64_t k = 1 + r % 50 + (next_random(&seed) % 2) * 50;
        int64_t got = min_operations(nums, 100, k);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("1000000 rounds over 100 values: sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}

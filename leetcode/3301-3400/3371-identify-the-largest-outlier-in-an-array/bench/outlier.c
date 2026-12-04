// LeetCode #3371 -- the bench in C, the ★ arm: the values counted in a
// hash table of its own (open addressing, grown at half full, as a map
// grows), each tried as the outlier, which works when the rest is twice
// another value; the largest that works kept.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define ROUNDS 240

typedef struct {
    int64_t key, count;
    char used;
} Slot;

typedef struct {
    Slot *slots;
    uint64_t cap, size;
} Counts;

static uint64_t mix(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    return h ^ (h >> 29);
}

static Slot *find(Counts *c, int64_t key) {
    uint64_t at = mix(key) & (c->cap - 1);
    while (c->slots[at].used && c->slots[at].key != key) at = (at + 1) & (c->cap - 1);
    return &c->slots[at];
}

static void bump(Counts *c, int64_t key) {
    if (2 * (c->size + 1) > c->cap) {
        Slot *old = c->slots;
        uint64_t old_cap = c->cap;
        c->cap *= 2;
        c->slots = calloc(c->cap, sizeof(Slot));
        for (uint64_t i = 0; i < old_cap; i++)
            if (old[i].used) *find(c, old[i].key) = old[i];
        free(old);
    }
    Slot *s = find(c, key);
    if (!s->used) {
        s->used = 1;
        s->key = key;
        s->count = 0;
        c->size++;
    }
    s->count++;
}

static int64_t get_largest_outlier(const int64_t *nums, int64_t n) {
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) total += nums[i];
    Counts c = {calloc(16, sizeof(Slot)), 16, 0};
    for (int64_t i = 0; i < n; i++) bump(&c, nums[i]);
    int found = 0;
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        int64_t rest = total - x;
        if (rest % 2 != 0) continue;
        int64_t half = rest / 2;
        int64_t need = half == x ? 2 : 1;
        Slot *s = find(&c, half);
        int64_t have = s->used ? s->count : 0;
        if (have >= need && (!found || x > best)) {
            best = x;
            found = 1;
        }
    }
    free(c.slots);
    return best;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

// n - 2 special values in pairs v and -v, one left over when odd, their
// sum, and an outlier, all from -top to top, shuffled
static int64_t planted(int64_t *seed, int64_t *values, int64_t n, int64_t top) {
    int64_t len = 0, sum = 0;
    for (int64_t p = 0; p < (n - 2) / 2; p++) {
        int64_t v = next_random(seed) % (2 * top + 1) - top;
        values[len++] = v;
        values[len++] = -v;
    }
    if ((n - 2) % 2 == 1) values[len++] = next_random(seed) % (2 * top + 1) - top;
    for (int64_t i = 0; i < len; i++) sum += values[i];
    values[len++] = sum;
    int64_t outlier = next_random(seed) % (2 * top + 1) - top;
    values[len++] = outlier;
    for (int64_t i = n - 1; i > 0; i--) {
        int64_t j = next_random(seed) % (i + 1);
        int64_t t = values[i];
        values[i] = values[j];
        values[j] = t;
    }
    return outlier;
}

int main(void) {
    // 10^5 values from -1000 to 1000, the constraints' most, with an
    // outlier planted, drawn once; then 240 rounds, the r-th swapping two
    // places and answering again
    int64_t seed = 3371;
    static int64_t nums[N];
    planted(&seed, nums, N, 1000);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        int64_t i = r * 7919 % N, j = r * 104729 % N;
        int64_t t = nums[i];
        nums[i] = nums[j];
        nums[j] = t;
        int64_t got = get_largest_outlier(nums, N);
        total += got;
        check = (check * 31 + got + 1000) % 1000000007;
    }
    printf("%d rounds over %d values: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}

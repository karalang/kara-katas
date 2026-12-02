// LeetCode #2537 bench, C: the ★ arm (a sliding window over a count of
// each value) over 40 arrays of 100000 values, 10 passes. The counts are
// a hand-written open-addressing hash table, allocated per call as the
// other languages allocate their maps.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define CASES 40

static int64_t seed = 2537;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

typedef struct {
    int64_t *keys;
    int64_t *vals;
    uint64_t mask;
} table;

static int64_t *slot(table *t, int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    uint64_t i = (h >> 32) & t->mask;
    while (t->keys[i] != 0 && t->keys[i] != key) i = (i + 1) & t->mask;
    if (t->keys[i] == 0) {
        t->keys[i] = key;
        t->vals[i] = 0;
    }
    return &t->vals[i];
}

static int64_t count_good(const int64_t *nums, int64_t n, int64_t k) {
    uint64_t cap = 16;
    while (cap < (uint64_t)n * 2) cap <<= 1;
    table t = {calloc(cap, sizeof(int64_t)), calloc(cap, sizeof(int64_t)), cap - 1};
    int64_t pairs = 0, left = 0, good = 0;
    for (int64_t r = 0; r < n; r++) {
        int64_t *c = slot(&t, nums[r]);
        pairs += *c;
        *c += 1;
        while (pairs >= k) {
            int64_t *d = slot(&t, nums[left]);
            *d -= 1;
            pairs -= *d;
            left++;
        }
        good += left;
    }
    free(t.keys);
    free(t.vals);
    return good;
}

int main(void) {
    static int64_t nums[CASES][N];
    int64_t ks[CASES];
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = next_random() % 2000 + 1;
        int64_t a = next_random();
        int64_t b = next_random();
        ks[c] = (a * 32768 + b) % 200000 + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t c = (start + i) % CASES;
            check = (check * 131 + count_good(nums[c], N, ks[c]) + pass) % 1000000007;
        }
    }
    printf("10 passes over 40 arrays of 100000 values: checksum %lld\n", (long long)check);
    return 0;
}

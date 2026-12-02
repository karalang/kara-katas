// LeetCode #2561 bench, C: the ★ arm (an open-addressing table of each
// cost's balance, then the cheapest half of the moving fruits paid for)
// over 50 pairs of baskets of 20000 fruits, 3 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define PAIRS 50
#define FRUITS 20000
#define SLOTS 65536

static int64_t seed = 2561;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

// keys are positive costs, 0 for an empty slot
static int64_t keys[SLOTS], counts[SLOTS];

static int64_t *slot(int64_t v) {
    uint64_t s = ((uint64_t)v * 0x9E3779B97F4A7C15ull) >> 48;
    while (keys[s] != 0 && keys[s] != v) s = (s + 1) & (SLOTS - 1);
    keys[s] = v;
    return &counts[s];
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t moving[2 * FRUITS];

static int64_t min_cost(const int64_t *b1, const int64_t *b2, int64_t n) {
    memset(keys, 0, sizeof keys);
    memset(counts, 0, sizeof counts);
    int64_t cheapest = b1[0];
    for (int64_t i = 0; i < n; i++) {
        *slot(b1[i]) += 1;
        if (b1[i] < cheapest) cheapest = b1[i];
    }
    for (int64_t i = 0; i < n; i++) {
        *slot(b2[i]) -= 1;
        if (b2[i] < cheapest) cheapest = b2[i];
    }
    int64_t m = 0;
    for (int64_t s = 0; s < SLOTS; s++) {
        if (keys[s] == 0) continue;
        int64_t surplus = counts[s];
        if (surplus % 2 != 0) return -1;
        if (surplus < 0) surplus = -surplus;
        for (int64_t k = 0; k < surplus / 2; k++) moving[m++] = keys[s];
    }
    qsort(moving, m, sizeof(int64_t), cmp);
    int64_t total = 0;
    for (int64_t i = 0; i < m / 2; i++) total += moving[i] < 2 * cheapest ? moving[i] : 2 * cheapest;
    return total;
}

int main(void) {
    static int64_t pool[2000];
    for (int i = 0; i < 2000; i++) pool[i] = wide_random() % 1000000000 + 1;
    static int64_t b1[PAIRS][FRUITS], b2[PAIRS][FRUITS];
    static int64_t all[2 * FRUITS];
    for (int p = 0; p < PAIRS; p++) {
        for (int k = 0; k < FRUITS; k++) {
            int64_t cost = pool[next_random() % 2000];
            all[2 * k] = cost;
            all[2 * k + 1] = cost;
        }
        for (int64_t i = 2 * FRUITS - 1; i > 0; i--) {
            int64_t j = wide_random() % (i + 1);
            int64_t t = all[i];
            all[i] = all[j];
            all[j] = t;
        }
        memcpy(b1[p], all, sizeof b1[p]);
        memcpy(b2[p], all + FRUITS, sizeof b2[p]);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 3; pass++) {
        for (int p = 0; p < PAIRS; p++) {
            for (int k = 0; k < 500; k++) {
                int64_t i = next_random() % FRUITS;
                int64_t j = next_random() % FRUITS;
                int64_t t = b1[p][i];
                b1[p][i] = b2[p][j];
                b2[p][j] = t;
            }
        }
        int64_t start = check % PAIRS;
        for (int64_t i = 0; i < PAIRS; i++) {
            int64_t c = (start + i) % PAIRS;
            int64_t a = min_cost(b1[c], b2[c], FRUITS);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("3 passes over 50 pairs of 20000 fruits: checksum %lld\n", (long long)check);
    return 0;
}

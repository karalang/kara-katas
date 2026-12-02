// LeetCode #2554 bench, C: the ★ arm (the smallest allowed integers taken
// while the sum stays within maxSum, the banned values in a hash set)
// over 200 cases with n = 10000, 5 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define CASES 200
#define BANNED 5000
#define SLOTS 16384

static int64_t seed = 2554;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// an open-addressing hash set of positive values, 0 for empty
static int64_t table[SLOTS];

static uint64_t slot(int64_t v) { return ((uint64_t)v * 0x9E3779B97F4A7C15ull) >> 50; }

static void insert(int64_t v) {
    uint64_t s = slot(v);
    while (table[s] != 0 && table[s] != v) s = (s + 1) & (SLOTS - 1);
    table[s] = v;
}

static int contains(int64_t v) {
    uint64_t s = slot(v);
    while (table[s] != 0) {
        if (table[s] == v) return 1;
        s = (s + 1) & (SLOTS - 1);
    }
    return 0;
}

static int64_t max_count(const int64_t *banned, int64_t b, int64_t n, int64_t max_sum) {
    memset(table, 0, sizeof table);
    for (int64_t i = 0; i < b; i++) insert(banned[i]);
    int64_t sum = 0, count = 0;
    for (int64_t i = 1; i <= n; i++) {
        if (contains(i)) continue;
        if (sum + i > max_sum) break;
        sum += i;
        count++;
    }
    return count;
}

int main(void) {
    static int64_t cases[CASES][BANNED];
    for (int c = 0; c < CASES; c++)
        for (int i = 0; i < BANNED; i++) cases[c][i] = next_random() % 10000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 5; pass++) {
        int64_t start = check % CASES, max_sum = 1000000 + pass * 10000000;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t a = max_count(cases[(start + i) % CASES], BANNED, 10000, max_sum);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("5 passes over 200 cases with n = 10000: checksum %lld\n", (long long)check);
    return 0;
}

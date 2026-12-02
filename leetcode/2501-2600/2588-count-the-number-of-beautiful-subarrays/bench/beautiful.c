// LeetCode #2588: Count the Number of Beautiful Subarrays -- the ★ arm in
// C, benched: the same prefix XORs counted in a hash map, here a small
// open-addressing table with linear probing (C has none built in), and
// the same workload as beautiful.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define VALUES 100000
#define ARRAYS 4
#define SLOTS 4096

static int64_t keys[SLOTS], vals[SLOTS];
static char used[SLOTS];

static int64_t *slot(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ull;
    size_t i = (size_t)(h >> 52) & (SLOTS - 1);
    while (used[i] && keys[i] != key) i = (i + 1) & (SLOTS - 1);
    if (!used[i]) {
        used[i] = 1;
        keys[i] = key;
        vals[i] = 0;
    }
    return &vals[i];
}

static int64_t beautiful_subarrays(const int64_t *nums, int64_t n) {
    memset(used, 0, sizeof used);
    *slot(0) = 1;
    int64_t prefix = 0, count = 0;
    for (int64_t i = 0; i < n; i++) {
        prefix ^= nums[i];
        int64_t *v = slot(prefix);
        count += *v;
        *v += 1;
    }
    return count;
}

static int64_t seed = 2588;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t arrays[ARRAYS][VALUES];

int main(void) {
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < VALUES; i++) arrays[a][i] = next_random() % 1024;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 30; pass++) {
        for (int a = 0; a < ARRAYS; a++) {
            int64_t at = wide() % VALUES;
            arrays[a][at] = next_random() % 1024;
        }
        int64_t start = check % ARRAYS;
        for (int i = 0; i < ARRAYS; i++)
            check = (check * 31 + beautiful_subarrays(arrays[(start + i) % ARRAYS], VALUES) + pass) % 1000000007;
    }
    printf("30 passes over 4 arrays of 100000 values: checksum %lld\n", (long long)check);
    return 0;
}

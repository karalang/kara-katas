// LeetCode #2584: Split the Array to Make Coprime Products -- the ★ arm in
// C, benched: the same trial division and sweep and the same workload as
// split.kara. C has no map, so the last place of each prime goes in an
// open-addressed hash table, and each number's primes (at most 7 distinct
// below 10^6) in a fixed row.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 10000
#define SLOTS 32768

static int64_t keys[SLOTS];
static int64_t places[SLOTS];

static size_t slot_of(int64_t key) {
    size_t s = (size_t)(((uint64_t)key * 0x9E3779B97F4A7C15ull) >> 49) & (SLOTS - 1);
    while (keys[s] != 0 && keys[s] != key) s = (s + 1) & (SLOTS - 1);
    return s;
}

static int64_t find_valid_split(const int64_t *nums, int64_t n) {
    static int64_t factors[N][8];
    static int count[N];
    memset(keys, 0, sizeof keys);
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        count[i] = 0;
        for (int64_t p = 2; p * p <= x; p++) {
            if (x % p == 0) {
                factors[i][count[i]++] = p;
                while (x % p == 0) x /= p;
            }
        }
        if (x > 1) factors[i][count[i]++] = x;
        for (int j = 0; j < count[i]; j++) {
            size_t s = slot_of(factors[i][j]);
            keys[s] = factors[i][j];
            places[s] = i;
        }
    }
    int64_t reach = 0;
    for (int64_t i = 0; i < n - 1; i++) {
        for (int j = 0; j < count[i]; j++) {
            int64_t at = places[slot_of(factors[i][j])];
            if (at > reach) reach = at;
        }
        if (reach == i) return i;
    }
    return -1;
}

static int64_t seed = 2584;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    static int64_t arrays[4][N];
    for (int a = 0; a < 4; a++)
        for (int i = 0; i < N; i++) arrays[a][i] = wide() % 1000000 + 1;
    int64_t count = 4, check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int a = 0; a < 4; a++) {
            int64_t at = wide() % N;
            arrays[a][at] = wide() % 1000000 + 1;
        }
        int64_t start = check % count;
        for (int64_t i = 0; i < count; i++) {
            check = (check * 31 + find_valid_split(arrays[(start + i) % count], N) + 1 + pass) % 1000000007;
        }
    }
    printf("20 passes over 4 arrays of 10000 values to 10^6: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #2964: Number of Divisible Triplet Sums -- C mirror of
// triplets.kara (★): the middle index fixed in turn, the remainders
// before it counted in an open-addressing hash table, and each k after
// it looking up the remainder an i needs.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { COUNT = 20, ROUNDS = 3, N = 1000, SLOTS = 2048 };

static int64_t keys[SLOTS], vals[SLOTS];
static unsigned char used[SLOTS];

static uint64_t home(int64_t key) { return (uint64_t)key * 0x9E3779B97F4A7C15ull >> 53; }

static int64_t lookup(int64_t key) {
    uint64_t h = home(key);
    while (used[h]) {
        if (keys[h] == key) return vals[h];
        h = (h + 1) & (SLOTS - 1);
    }
    return 0;
}

static void bump(int64_t key) {
    uint64_t h = home(key);
    while (used[h] && keys[h] != key) h = (h + 1) & (SLOTS - 1);
    if (!used[h]) {
        used[h] = 1;
        keys[h] = key;
        vals[h] = 0;
    }
    vals[h]++;
}

static int64_t divisible_triplet_count(const int64_t *nums, int64_t n, int64_t d) {
    memset(used, 0, sizeof used);
    int64_t count = 0;
    for (int64_t j = 0; j < n; j++) {
        for (int64_t k = j + 1; k < n; k++) count += lookup((d - (nums[j] + nums[k]) % d) % d);
        bump(nums[j] % d);
    }
    return count;
}

static int64_t seed = 2964;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t nums[COUNT][N];
static int64_t ds[COUNT];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            nums[c][i] = 1 + (hi * 32768 + next_random()) % 1000000000;
        }
        ds[c] = 1 + next_random() % 100;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + divisible_triplet_count(nums[c], N, ds[c]) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

// LeetCode #2963: Count the Number of Good Partitions -- C mirror of
// good.kara (★): each number's last place in an open-addressing hash
// table, then one scan that closes a block where it reaches the furthest
// last place.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { COUNT = 2000, ROUNDS = 5, N = 1000, SLOTS = 4096 };
static const int64_t P = 1000000007;

static int64_t keys[SLOTS], vals[SLOTS];
static unsigned char used[SLOTS];

static int64_t *slot(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ull >> 52;
    while (used[h] && keys[h] != key) h = (h + 1) & (SLOTS - 1);
    if (!used[h]) {
        used[h] = 1;
        keys[h] = key;
    }
    return &vals[h];
}

static int64_t number_of_good_partitions(const int64_t *nums, int64_t n) {
    memset(used, 0, sizeof used);
    for (int64_t i = 0; i < n; i++) *slot(nums[i]) = i;
    int64_t reach = 0, ways = 1;
    for (int64_t i = 0; i < n; i++) {
        int64_t last = *slot(nums[i]);
        if (last > reach) reach = last;
        if (i == reach && i + 1 < n) ways = ways * 2 % P;
    }
    return ways;
}

static int64_t seed = 2963;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t nums[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int64_t i = 0; i < N; i++) nums[c][i] = 1 + i / 10 * 10 + next_random() % 12;
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + number_of_good_partitions(nums[c], N) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

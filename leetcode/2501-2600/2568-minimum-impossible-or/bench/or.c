// LeetCode #2568 bench, C: the ★ arm (the least power of two missing from
// a set of the numbers) over 100 arrays of 10000 numbers, 10 passes. The
// set is an open-addressing hash table cleared between arrays by a
// generation stamp.
#include <stdint.h>
#include <stdio.h>

#define ARRAYS 100
#define NUMS 10000
#define SLOTS (1 << 15)

static int64_t seed = 2568;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t draw(void) {
    if (next_random() % 2 == 0) return (int64_t)1 << (next_random() % 20);
    return wide_random() % 1000000000 + 1;
}

static int64_t keys[SLOTS];
static int32_t stamp[SLOTS];
static int32_t generation = 0;

static uint64_t slot_of(int64_t key) {
    uint64_t h = ((uint64_t)key * 0x9E3779B97F4A7C15ull) >> 49;
    while (stamp[h] == generation && keys[h] != key) h = (h + 1) & (SLOTS - 1);
    return h;
}

static int64_t min_impossible_or(const int64_t *nums, int64_t n) {
    generation++;
    for (int64_t i = 0; i < n; i++) {
        uint64_t h = slot_of(nums[i]);
        stamp[h] = generation;
        keys[h] = nums[i];
    }
    int64_t p = 1;
    while (stamp[slot_of(p)] == generation) p *= 2;
    return p;
}

int main(void) {
    static int64_t arrays[ARRAYS][NUMS];
    for (int k = 0; k < ARRAYS; k++)
        for (int i = 0; i < NUMS; i++) arrays[k][i] = draw();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int k = 0; k < ARRAYS; k++) {
            int64_t at = next_random() % NUMS;
            arrays[k][at] = (int64_t)1 << (next_random() % 20);
        }
        int64_t start = check % ARRAYS;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t v = min_impossible_or(arrays[(start + i) % ARRAYS], NUMS);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 100 arrays of 10000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

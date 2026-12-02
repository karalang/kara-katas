// LeetCode #2936 bench -- mirror of blocks.kara: from each block's first
// cell, a binary search for its last cell.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define BLOCKS 1000

typedef struct {
    int64_t ends[BLOCKS];
    int64_t values[BLOCKS];
    int64_t len;
} BigArray;

static int64_t at(const BigArray *a, int64_t index) {
    int64_t lo = 0, hi = a->len - 1;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (a->ends[mid] > index)
            hi = mid;
        else
            lo = mid + 1;
    }
    return a->values[lo];
}

static int64_t size(const BigArray *a) { return a->ends[a->len - 1]; }

static int64_t count_blocks(const BigArray *nums) {
    int64_t n = size(nums);
    int64_t blocks = 0, start = 0;
    while (start < n) {
        int64_t value = at(nums, start);
        int64_t lo = start, hi = n - 1;
        while (lo < hi) {
            int64_t mid = lo + (hi - lo + 1) / 2;
            if (at(nums, mid) == value)
                lo = mid;
            else
                hi = mid - 1;
        }
        blocks += 1;
        start = lo + 1;
    }
    return blocks;
}

static int64_t seed = 2936;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 60, rounds = 2;
    BigArray *cases = malloc(sizeof(BigArray) * count);
    for (int c = 0; c < count; c++) {
        int64_t total = 0;
        for (int b = 0; b < BLOCKS; b++) {
            int64_t x = next_random();
            int64_t y = next_random();
            total += 1 + (x * 32768 + y) % 1000000000000LL;
            cases[c].ends[b] = total;
        }
        for (int b = 0; b < BLOCKS; b++) cases[c].values[b] = 1 + (int64_t)b * 40000 + next_random();
        cases[c].len = BLOCKS;
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + count_blocks(&cases[c]) + round) % 1000000007;
    printf("%d arrays of 1000 blocks, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(cases);
    return 0;
}

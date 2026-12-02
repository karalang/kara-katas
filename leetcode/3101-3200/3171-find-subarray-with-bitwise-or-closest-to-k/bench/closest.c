// Mirror of closest.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3171;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value(int64_t top) {
    int64_t hi = next_random();
    int64_t lo = next_random();
    return 1 + (hi * 32768 + lo) % top;
}

#define N 100000

static int64_t minimum_difference(const int64_t *nums, int64_t n, int64_t k) {
    // at most 31 distinct ORs end at an index; room for one more each round
    int64_t ending[64], next[64];
    int64_t ending_len = 0;
    int64_t best = INT64_MAX;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        int64_t next_len = 0;
        next[next_len++] = x;
        for (int64_t j = 0; j < ending_len; j++) {
            int64_t joined = ending[j] | x;
            if (joined != next[next_len - 1]) next[next_len++] = joined;
        }
        for (int64_t j = 0; j < next_len; j++) {
            int64_t gap = k > next[j] ? k - next[j] : next[j] - k;
            if (gap < best) best = gap;
        }
        for (int64_t j = 0; j < next_len; j++) ending[j] = next[j];
        ending_len = next_len;
    }
    return best;
}

int main(void) {
    static int64_t nums[16][N];
    int64_t ks[16];
    for (int c = 0; c < 16; c++) {
        for (int i = 0; i < N; i++) {
            nums[c][i] = c % 2 == 0 ? value(1000000000) : (int64_t)1 << (next_random() % 30);
        }
        ks[c] = value(1000000000);
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 16; c++) {
        int64_t gap = minimum_difference(nums[c], N, ks[c]);
        total += gap;
        check = (check * 31 + gap) % 1000000007;
    }
    printf("16 arrays of 100000 values: gaps sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}

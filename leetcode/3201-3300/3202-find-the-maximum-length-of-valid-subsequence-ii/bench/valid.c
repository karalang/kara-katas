// Mirror of valid.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1000

static int64_t seed = 3202;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t maximum_length(const int64_t *nums, int64_t n, int64_t k) {
    int64_t **best = malloc(k * sizeof(int64_t *));
    for (int64_t i = 0; i < k; i++) best[i] = calloc(k, sizeof(int64_t));
    int64_t longest = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i] % k;
        for (int64_t y = 0; y < k; y++) {
            best[y][x] = best[x][y] + 1;
            if (best[y][x] > longest) longest = best[y][x];
        }
    }
    for (int64_t i = 0; i < k; i++) free(best[i]);
    free(best);
    return longest;
}

int main(void) {
    int64_t arrays[4][N];
    for (int t = 0; t < 4; t++) {
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            arrays[t][i] = 1 + (hi * 32768 + lo) % 10000000;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 12; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t length = maximum_length(arrays[t], N, 1000);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    printf("4 arrays of 1000 values with k of 1000, 12 rounds: length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

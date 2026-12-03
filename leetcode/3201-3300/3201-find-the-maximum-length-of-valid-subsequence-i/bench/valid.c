// Mirror of valid.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 200000

static int64_t seed = 3201;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t maximum_length(const int64_t *nums, int64_t n) {
    int64_t evens = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] % 2 == 0) evens++;
    int64_t odds = n - evens;
    int64_t alternating = 1;
    for (int64_t i = 1; i < n; i++)
        if (nums[i] % 2 != nums[i - 1] % 2) alternating++;
    int64_t best = evens > odds ? evens : odds;
    return best > alternating ? best : alternating;
}

int main(void) {
    int64_t *arrays[20];
    for (int t = 0; t < 20; t++) {
        arrays[t] = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            arrays[t][i] = 1 + (hi * 32768 + lo) % 10000000;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 5; round++) {
        for (int t = 0; t < 20; t++) {
            int64_t length = maximum_length(arrays[t], N);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    printf("20 arrays of 200000 values, 5 rounds: length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 20; t++) free(arrays[t]);
    return 0;
}

// Mirror of cost.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t seed = 3196;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t maximum_total_cost(const int64_t *nums, int64_t n) {
    int64_t added = nums[0];
    int64_t subtracted = INT64_MIN;
    for (int64_t i = 1; i < n; i++) {
        int64_t x = nums[i];
        int64_t next_added = (added > subtracted ? added : subtracted) + x;
        subtracted = added - x;
        added = next_added;
    }
    return added > subtracted ? added : subtracted;
}

int main(void) {
    int64_t *arrays[20];
    for (int t = 0; t < 20; t++) {
        arrays[t] = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            arrays[t][i] = (hi * 32768 + lo) % 2000000001 - 1000000000;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 25; round++) {
        for (int t = 0; t < 20; t++) {
            int64_t cost = maximum_total_cost(arrays[t], N);
            total += cost;
            check = (check * 31 + cost % 1000000007 + 1000000007) % 1000000007;
        }
    }
    printf("20 arrays of 100000 values, 25 rounds: cost sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 20; t++) free(arrays[t]);
    return 0;
}

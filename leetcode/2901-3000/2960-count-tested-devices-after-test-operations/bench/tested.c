// LeetCode #2960: Count Tested Devices After Test Operations -- C mirror
// of tested.kara (★): a running count, each device tested when its
// battery is above the number tested before it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { COUNT = 100000, ROUNDS = 3, N = 100 };

static int64_t count_tested_devices(const int64_t *battery, int64_t n) {
    int64_t tested = 0;
    for (int64_t i = 0; i < n; i++)
        if (battery[i] > tested) tested++;
    return tested;
}

static int64_t seed = 2960;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t *battery = malloc((size_t)COUNT * N * sizeof *battery);
    for (size_t k = 0; k < (size_t)COUNT * N; k++) battery[k] = next_random() % 101;
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + count_tested_devices(battery + (size_t)c * N, N) + round) % 1000000007;
    printf("%d rows of 100 devices, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(battery);
    return 0;
}

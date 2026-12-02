// LeetCode #3028: Ant on the Boundary -- the bench twin of ant.kara:
// the ant's place kept as a running sum, and a return counted whenever
// a whole move ends on the boundary.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t return_to_boundary_count(const int64_t *nums, int64_t n) {
    int64_t place = 0, returns = 0;
    for (int64_t i = 0; i < n; i++) {
        place += nums[i];
        if (place == 0)
            returns++;
    }
    return returns;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 100000, n = 100, rounds = 20;
    int64_t seed = 3028;
    int64_t *cases = malloc(count * n * sizeof(int64_t));
    for (int64_t i = 0; i < count * n; i++) {
        int64_t step = 1 + next_random(&seed) % 3;
        cases[i] = next_random(&seed) % 2 == 0 ? step : -step;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + return_to_boundary_count(cases + c * n, n) + round) % 1000000007;
    printf("%lld walks of %lld steps, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

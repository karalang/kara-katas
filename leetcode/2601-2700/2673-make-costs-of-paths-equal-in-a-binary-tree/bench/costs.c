// LeetCode #2673: Make Costs of Paths Equal in a Binary Tree -- the ★ arm
// in C, benched: from the last parent up to the root, the two children's
// heaviest paths are evened and the heavier added to the parent, the same
// workload as costs.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t min_increments(int64_t n, const int64_t *cost) {
    int64_t *below = malloc(sizeof(int64_t) * n);
    memcpy(below, cost, sizeof(int64_t) * n);
    int64_t raised = 0;
    for (int64_t i = n / 2 - 1; i >= 0; i--) {
        int64_t left = below[2 * i + 1], right = below[2 * i + 2];
        raised += left > right ? left - right : right - left;
        below[i] += left > right ? left : right;
    }
    free(below);
    return raised;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = (1 << 17) - 1, seed = 2673;
    int64_t *cost = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) cost[i] = 1 + place(&seed, 10000);
    int64_t check = 0;
    for (int64_t p = 0; p < 600; p++) {
        for (int k = 0; k < 1000; k++) {
            int64_t at = place(&seed, n);
            cost[at] = 1 + place(&seed, 10000);
        }
        int64_t answer = min_increments(n, cost);
        check = (check * 1009 + answer + p) % 1000000007;
    }
    printf("600 passes over %lld nodes: checksum %lld\n", (long long)n, (long long)check);
    free(cost);
    return 0;
}

// LeetCode #3402 bench -- C: the star arm (scan each
// column carrying the previous fixed value) on 4000
// random 50 x 50 grids from the LCG, values in 0..2500.
// The checksum folds in each answer. Generation is inside
// the timed region for every implementation. The grid is
// a flat 50 x 50 array reused across cases.
#include <stdio.h>

static long long minimum_operations(const long long *grid) {
    long long ops = 0;
    for (long long j = 0; j < 50; j++) {
        long long prev = -1;
        for (long long i = 0; i < 50; i++) {
            long long v = grid[i * 50 + j];
            long long cur = v > prev ? v : prev + 1;
            ops += cur - v;
            prev = cur;
        }
    }
    return ops;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3402;
    long long check = 0;
    long long grid[50 * 50];
    for (int c = 0; c < 4000; c++) {
        for (int i = 0; i < 50 * 50; i++) {
            grid[i] = next_random(&seed) % 2500;
        }
        check = (check * 131 + minimum_operations(grid)) % 1000000007;
    }
    printf("4000 random cases: checksum %lld\n", check);
    return 0;
}

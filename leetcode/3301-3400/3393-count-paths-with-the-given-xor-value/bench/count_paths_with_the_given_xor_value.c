// LeetCode #3393 bench -- C: the star arm (iterative DP over
// the XOR dimension, one rolling row of 16 counts per column)
// on 24 random 300 x 300 grids from the LCG, values and k in
// 0..16 -- the constraint-size grid, so each case is 90000
// cells x 16 XOR states. The checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static long long count_paths_with_xor_value(const long long *grid, long long m,
                                            long long n, long long k) {
    long long *dp = calloc((size_t)n * 16, sizeof(long long));
    for (long long i = 0; i < m; i++) {
        for (long long j = 0; j < n; j++) {
            long long nxt[16];
            for (long long x = 0; x < 16; x++) {
                long long above = i > 0 ? dp[j * 16 + x] : 0;
                long long left = j > 0 ? dp[(j - 1) * 16 + x] : 0;
                long long base = (i == 0 && j == 0 && x == 0) ? 1 : 0;
                nxt[x ^ grid[i * n + j]] = (above + left + base) % 1000000007;
            }
            for (long long x = 0; x < 16; x++) dp[j * 16 + x] = nxt[x];
        }
    }
    long long answer = dp[(n - 1) * 16 + k];
    free(dp);
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3393;
    long long check = 0;
    long long *grid = malloc(300 * 300 * sizeof(long long));
    for (int c = 0; c < 24; c++) {
        long long k = next_random(&seed) % 16;
        for (long long i = 0; i < 300 * 300; i++) {
            grid[i] = next_random(&seed) % 16;
        }
        check = (check * 131 + count_paths_with_xor_value(grid, 300, 300, k))
              % 1000000007;
    }
    free(grid);
    printf("24 random cases: checksum %lld\n", check);
    return 0;
}

// LeetCode #3418 bench -- C: the star arm
// (rolling-row DP with three neutralization layers)
// on 5 grids from the LCG, each 500x500 (the
// constraint maximum) with values in -1000..1000.
// The checksum folds in each answer. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long maximum_amount(const long long *coins, long long m,
                                long long n) {
    if (m == 0 || n == 0) {
        return 0;
    }
    const long long neg = -1000000000LL;
    long long *prev = malloc(n * 3 * sizeof(long long));
    long long *cur = malloc(n * 3 * sizeof(long long));
    for (long long j = 0; j < n * 3; j++) {
        prev[j] = neg;
    }
    for (long long i = 0; i < m; i++) {
        for (long long j = 0; j < n * 3; j++) {
            cur[j] = neg;
        }
        for (long long j = 0; j < n; j++) {
            long long v = coins[i * n + j];
            for (long long k = 0; k < 3; k++) {
                long long best = neg;
                long long best_prev_layer = neg;
                if (i == 0 && j == 0) {
                    best = 0;
                    best_prev_layer = 0;
                } else {
                    if (i > 0) {
                        if (prev[j * 3 + k] > best) {
                            best = prev[j * 3 + k];
                        }
                        if (k > 0 && prev[j * 3 + k - 1] > best_prev_layer) {
                            best_prev_layer = prev[j * 3 + k - 1];
                        }
                    }
                    if (j > 0) {
                        if (cur[(j - 1) * 3 + k] > best) {
                            best = cur[(j - 1) * 3 + k];
                        }
                        if (k > 0 &&
                            cur[(j - 1) * 3 + k - 1] > best_prev_layer) {
                            best_prev_layer = cur[(j - 1) * 3 + k - 1];
                        }
                    }
                }
                long long cand = best + v;
                if (v < 0 && k > 0 && best_prev_layer > cand) {
                    cand = best_prev_layer;
                }
                cur[j * 3 + k] = cand;
            }
        }
        long long *tmp = prev;
        prev = cur;
        cur = tmp;
    }
    long long ans = prev[(n - 1) * 3 + 2];
    free(prev);
    free(cur);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3418;
    long long check = 0;
    long long *grid = malloc(500 * 500 * sizeof(long long));
    for (int q = 0; q < 5; q++) {
        for (int i = 0; i < 500 * 500; i++) {
            grid[i] = next_random(&seed) % 2001 - 1000;
        }
        long long got = maximum_amount(grid, 500, 500);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    free(grid);
    printf("5 queries: checksum %lld\n", check);
    return 0;
}

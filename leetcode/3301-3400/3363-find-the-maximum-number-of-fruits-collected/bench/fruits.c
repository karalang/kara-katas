// LeetCode #3363 -- the bench in C, the ★ arm: the diagonal for the child
// from the top left, a walk down the rows keeping the best for each
// column for the child from the top right, and the same walk over the
// grid transposed for the child from the bottom left.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1000
#define ROUNDS 12

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t from_top_right(int64_t **fruits, int64_t n) {
    int64_t *best = malloc(n * sizeof(int64_t));
    for (int64_t k = 0; k < n; k++) best[k] = -1;
    best[n - 1] = fruits[0][n - 1];
    for (int64_t i = 1; i < n; i++) {
        int64_t *next = malloc(n * sizeof(int64_t));
        for (int64_t k = 0; k < n; k++) next[k] = -1;
        for (int64_t j = max64(i, n - 1 - i); j < n; j++) {
            int64_t came = -1;
            int64_t hi = j + 2 < n ? j + 2 : n;
            for (int64_t k = max64(j - 1, 0); k < hi; k++) came = max64(came, best[k]);
            if (came >= 0) next[j] = came + (j == i ? 0 : fruits[i][j]);
        }
        free(best);
        best = next;
    }
    int64_t out = best[n - 1];
    free(best);
    return out;
}

static int64_t max_collected_fruits(int64_t **fruits, int64_t n) {
    int64_t diagonal = 0;
    for (int64_t i = 0; i < n; i++) diagonal += fruits[i][i];
    int64_t **transposed = malloc(n * sizeof(int64_t *));
    for (int64_t j = 0; j < n; j++) {
        transposed[j] = malloc(n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) transposed[j][i] = fruits[i][j];
    }
    int64_t out = diagonal + from_top_right(fruits, n) + from_top_right(transposed, n);
    for (int64_t j = 0; j < n; j++) free(transposed[j]);
    free(transposed);
    return out;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // a 1000 by 1000 grid, the constraints' most, values up to 1000 drawn
    // once; then 12 rounds, the r-th setting one room to (37 r) % 1001
    // and answering again
    int64_t seed = 3363;
    int64_t **grid = malloc(N * sizeof(int64_t *));
    for (int64_t i = 0; i < N; i++) {
        grid[i] = malloc(N * sizeof(int64_t));
        for (int64_t j = 0; j < N; j++) grid[i][j] = next_random(&seed) % 1001;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        grid[r * 7919 % N][r * 104729 % N] = r * 37 % 1001;
        int64_t got = max_collected_fruits(grid, N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d rounds over %d by %d rooms: sum %lld, checksum %lld\n", ROUNDS, N, N, (long long)total, (long long)check);
    for (int64_t i = 0; i < N; i++) free(grid[i]);
    free(grid);
    return 0;
}

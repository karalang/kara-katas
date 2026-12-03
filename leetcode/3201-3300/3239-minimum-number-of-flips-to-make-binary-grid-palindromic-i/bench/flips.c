// LeetCode #3239 -- rows and columns are made palindromic apart: each
// pair of cells mirrored in a row costs one flip when they differ, and
// likewise down a column. Two pointers walk in from both ends of every
// row and every column, and the cheaper total is the answer. O(m n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t m, n;
    int64_t *cells; /* row by row */
} grid_t;

static int64_t min_flips(const grid_t *g) {
    int64_t m = g->m, n = g->n;
    int64_t rows = 0;
    for (int64_t r = 0; r < m; r++) {
        for (int64_t i = 0, j = n - 1; i < j; i++, j--) {
            if (g->cells[r * n + i] != g->cells[r * n + j]) {
                rows++;
            }
        }
    }
    int64_t columns = 0;
    for (int64_t c = 0; c < n; c++) {
        for (int64_t i = 0, j = m - 1; i < j; i++, j--) {
            if (g->cells[i * n + c] != g->cells[j * n + c]) {
                columns++;
            }
        }
    }
    return rows < columns ? rows : columns;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 30 grids of up to 200000 cells, the constraints' most, 100 to 999
       rows, a 1 one time in 2 to 5; all drawn before any is answered,
       each answered 4 rounds over */
    int64_t seed = 3239;
    grid_t grids[30];
    for (int t = 0; t < 30; t++) {
        int64_t m = 100 + next_random(&seed) % 900;
        int64_t one_in = 2 + next_random(&seed) % 4;
        int64_t n = 200000 / m;
        grids[t].m = m;
        grids[t].n = n;
        grids[t].cells = malloc(sizeof(int64_t) * m * n);
        for (int64_t k = 0; k < m * n; k++) {
            grids[t].cells[k] = next_random(&seed) % one_in == 0 ? 1 : 0;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 4; round++) {
        for (int t = 0; t < 30; t++) {
            int64_t flips = min_flips(&grids[t]);
            total += flips;
            check = (check * 31 + flips) % 1000000007;
        }
    }
    for (int t = 0; t < 30; t++) {
        free(grids[t].cells);
    }
    printf("30 grids of up to 200000 cells, 4 rounds: flip sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

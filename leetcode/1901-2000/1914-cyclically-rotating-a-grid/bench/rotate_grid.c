// LeetCode #1914: Cyclically Rotating a Grid --
// the bench in C: the ★ arm over 20000 calls, as rotate_grid.kara. Each
// grid is an array of row pointers, as LeetCode's C signature takes it,
// and each call allocates its answer the same way.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t **rotate_grid(int64_t **grid, int m, int n, int64_t k) {
    int64_t **out = malloc(m * sizeof *out);
    for (int i = 0; i < m; i++) {
        out[i] = malloc(n * sizeof **out);
        for (int j = 0; j < n; j++) out[i][j] = grid[i][j];
    }
    int *ci = malloc(2 * (m + n) * sizeof *ci), *cj = malloc(2 * (m + n) * sizeof *cj);
    for (int layer = 0; layer < (m < n ? m : n) / 2; layer++) {
        int top = layer, left = layer, bottom = m - 1 - layer, right = n - 1 - layer, len = 0;
        for (int j = left; j < right; j++) { ci[len] = top; cj[len++] = j; }
        for (int i = top; i < bottom; i++) { ci[len] = i; cj[len++] = right; }
        for (int j = right; j > left; j--) { ci[len] = bottom; cj[len++] = j; }
        for (int i = bottom; i > top; i--) { ci[len] = i; cj[len++] = left; }
        int shift = (int)(k % len);
        for (int p = 0; p < len; p++) {
            int s = (p + shift) % len;
            out[ci[p]][cj[p]] = grid[ci[s]][cj[s]];
        }
    }
    free(ci); free(cj);
    return out;
}

static int64_t seed = 1914;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t **grids[20];
    for (int g = 0; g < 20; g++) {
        grids[g] = malloc(50 * sizeof *grids[g]);
        for (int i = 0; i < 50; i++) {
            grids[g][i] = malloc(50 * sizeof **grids[g]);
            for (int j = 0; j < 50; j++) grids[g][i][j] = 1 + next_random() % 5000;
        }
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 20000; i++) {
        int64_t k = 1 + (check * 7919 + i) % 1000000000;
        int64_t **turned = rotate_grid(grids[(check + i) % 20], 50, 50, k);
        int a = (int)(i % 50), b = (int)((i / 50) % 50);
        check = (check * 31 + turned[a][b] + turned[49 - a][0]) % 1000000007;
        for (int r = 0; r < 50; r++) free(turned[r]);
        free(turned);
    }
    printf("20000 calls: checksum %lld\n", (long long)check);
    return 0;
}

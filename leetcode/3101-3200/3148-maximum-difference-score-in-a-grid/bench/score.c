// LeetCode #3148 -- the ★ arm in C: a path's score is its last cell less
// its first, so each cell's best is itself less the least cell of the
// rectangle up and to its left, not counting itself. The grid is one
// row-major block.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_score(const int64_t *grid, int m, int n) {
    int64_t none = INT64_MAX;
    int64_t *least = malloc(sizeof(int64_t) * m * n);
    int64_t best = INT64_MIN;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            int64_t above = i > 0 ? least[(i - 1) * n + j] : none;
            int64_t beside = j > 0 ? least[i * n + j - 1] : none;
            int64_t before = above < beside ? above : beside;
            int64_t cell = grid[i * n + j];
            if (before != none && cell - before > best) best = cell - before;
            least[i * n + j] = before < cell ? before : cell;
        }
    }
    free(least);
    return best;
}

static int64_t seed = 3148;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static const int shapes[6][2] = {{316, 316}, {2, 50000}, {50000, 2}, {100, 1000}, {1000, 100}, {250, 400}};
    int64_t *grids[6];
    for (int g = 0; g < 6; g++) {
        int cells = shapes[g][0] * shapes[g][1];
        grids[g] = malloc(sizeof(int64_t) * cells);
        for (int c = 0; c < cells; c++) {
            int64_t a = next_random();
            int64_t b = next_random();
            grids[g][c] = 1 + (a * 32768 + b) % 100000;
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 20; r++)
        for (int g = 0; g < 6; g++)
            check = (check * 31 + max_score(grids[g], shapes[g][0], shapes[g][1]) + 100000) % 1000000007;
    printf("6 grids of 10^5 cells, 20 rounds: checksum %lld\n", (long long)check);
    for (int g = 0; g < 6; g++) free(grids[g]);
    return 0;
}

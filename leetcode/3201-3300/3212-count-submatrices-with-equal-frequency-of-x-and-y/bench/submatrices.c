// Mirror of submatrices.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define M 1000
#define N 1000

static int64_t seed = 3212;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// one allocation per row, like the Kara arm's Vec[Vec[char]]
static char **draw(int64_t odds) {
    char **grid = malloc(M * sizeof(char *));
    for (int i = 0; i < M; i++) {
        grid[i] = malloc(N);
        for (int j = 0; j < N; j++) {
            int64_t r = next_random() % odds;
            grid[i][j] = r == 0 ? 'X' : r == 1 ? 'Y' : '.';
        }
    }
    return grid;
}

static int64_t number_of_submatrices(char **grid, int64_t m, int64_t n) {
    int64_t *col_x = calloc(n, sizeof(int64_t));
    int64_t *col_y = calloc(n, sizeof(int64_t));
    int64_t count = 0;
    for (int64_t i = 0; i < m; i++) {
        const char *row = grid[i];
        int64_t xs = 0, ys = 0;
        for (int64_t j = 0; j < n; j++) {
            if (row[j] == 'X') col_x[j]++;
            else if (row[j] == 'Y') col_y[j]++;
            xs += col_x[j];
            ys += col_y[j];
            if (xs > 0 && xs == ys) count++;
        }
    }
    free(col_x);
    free(col_y);
    return count;
}

int main(void) {
    int64_t odds[3] = {2, 3, 5};
    char **grids[3];
    for (int t = 0; t < 3; t++) grids[t] = draw(odds[t]);
    int64_t total = 0, check = 0;
    for (int round = 0; round < 8; round++) {
        for (int t = 0; t < 3; t++) {
            int64_t count = number_of_submatrices(grids[t], M, N);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("3 grids of 1000 x 1000, 8 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 3; t++) {
        for (int i = 0; i < M; i++) free(grids[t][i]);
        free(grids[t]);
    }
    return 0;
}

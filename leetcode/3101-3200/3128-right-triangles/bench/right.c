// LeetCode #3128 bench -- the ★ arm: every 1 is the right-angle corner of
// (ones in its row less itself) x (ones in its column less itself)
// triangles.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t number_of_right_triangles(int64_t **grid, int64_t rows, int64_t cols) {
    int64_t *in_row = calloc((size_t)rows, sizeof(int64_t)), *in_col = calloc((size_t)cols, sizeof(int64_t));
    for (int64_t i = 0; i < rows; i++)
        for (int64_t j = 0; j < cols; j++) {
            in_row[i] += grid[i][j];
            in_col[j] += grid[i][j];
        }
    int64_t total = 0;
    for (int64_t i = 0; i < rows; i++)
        for (int64_t j = 0; j < cols; j++)
            if (grid[i][j] == 1) total += (in_row[i] - 1) * (in_col[j] - 1);
    free(in_row);
    free(in_col);
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 8, rows = 1000, cols = 1000, seed = 3128;
    int64_t ***grids = malloc(sizeof(int64_t **) * (size_t)count);
    for (int64_t g = 0; g < count; g++) {
        int64_t ones = 1 + g;
        grids[g] = malloc(sizeof(int64_t *) * (size_t)rows);
        for (int64_t i = 0; i < rows; i++) {
            grids[g][i] = malloc(sizeof(int64_t) * (size_t)cols);
            for (int64_t j = 0; j < cols; j++) grids[g][i][j] = next_random(&seed) % 10 < ones ? 1 : 0;
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 3; r++)
        for (int64_t g = 0; g < count; g++)
            check = (check * 31 + number_of_right_triangles(grids[g], rows, cols) % 1000000007) % 1000000007;
    printf("%lld grids of %lld x %lld, 3 rounds: checksum %lld\n", (long long)count, (long long)rows, (long long)cols, (long long)check);
    for (int64_t g = 0; g < count; g++) {
        for (int64_t i = 0; i < rows; i++) free(grids[g][i]);
        free(grids[g]);
    }
    free(grids);
    return 0;
}

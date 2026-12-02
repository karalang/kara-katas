// LeetCode #3122 bench -- the ★ arm: best[v] is the cheapest for the
// columns so far with the last one made all v; the next column adds its
// cells that are not v to the cheapest best[u], u != v.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t minimum_operations(int64_t **grid, int64_t rows, int64_t cols) {
    int64_t best[10] = {0};
    for (int64_t j = 0; j < cols; j++) {
        int64_t have[10] = {0};
        for (int64_t i = 0; i < rows; i++) have[grid[i][j]]++;
        int64_t next[10];
        for (int v = 0; v < 10; v++) {
            int64_t cheapest = INT64_MAX;
            for (int u = 0; u < 10; u++)
                if (u != v && best[u] < cheapest) cheapest = best[u];
            next[v] = cheapest + rows - have[v];
        }
        for (int v = 0; v < 10; v++) best[v] = next[v];
    }
    int64_t answer = best[0];
    for (int v = 1; v < 10; v++)
        if (best[v] < answer) answer = best[v];
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 8, rows = 600, cols = 600, seed = 3122;
    int64_t ***grids = malloc(sizeof(int64_t **) * (size_t)count);
    int64_t *favourite = malloc(sizeof(int64_t) * (size_t)cols);
    for (int64_t g = 0; g < count; g++) {
        int64_t lean = g % 8;
        for (int64_t j = 0; j < cols; j++) favourite[j] = next_random(&seed) % 10;
        grids[g] = malloc(sizeof(int64_t *) * (size_t)rows);
        for (int64_t i = 0; i < rows; i++) {
            grids[g][i] = malloc(sizeof(int64_t) * (size_t)cols);
            for (int64_t j = 0; j < cols; j++)
                grids[g][i][j] = next_random(&seed) % 10 < lean ? favourite[j] : next_random(&seed) % 10;
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 15; r++)
        for (int64_t g = 0; g < count; g++) check = (check * 31 + minimum_operations(grids[g], rows, cols)) % 1000000007;
    printf("%lld grids of %lld x %lld, 15 rounds: checksum %lld\n", (long long)count, (long long)rows, (long long)cols, (long long)check);
    for (int64_t g = 0; g < count; g++) {
        for (int64_t i = 0; i < rows; i++) free(grids[g][i]);
        free(grids[g]);
    }
    free(grids);
    free(favourite);
    return 0;
}

// LeetCode #3311 -- the bench, in C, the same as grid.kara: a corner of
// the fewest neighbours, the first row walked from it to the unplaced
// neighbour of fewest neighbours until a node with as few as the corner
// closes it, and each later row the unplaced neighbours of the row
// above. A node has at most four neighbours, so they sit in a fixed
// array of four per node, and the grid is one array read row by row.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// the grid row by row into `grid`; its width returned
static int64_t construct_grid_layout(int64_t n, const int64_t *edges, int64_t m, int64_t *grid) {
    int64_t *near = malloc((size_t)n * 4 * sizeof(int64_t));
    int64_t *count = calloc((size_t)n, sizeof(int64_t));
    for (int64_t i = 0; i < m; i++) {
        int64_t a = edges[2 * i], b = edges[2 * i + 1];
        near[a * 4 + count[a]++] = b;
        near[b * 4 + count[b]++] = a;
    }
    int64_t corner = 0;
    for (int64_t x = 0; x < n; x++) {
        if (count[x] < count[corner]) corner = x;
    }
    char *placed = calloc((size_t)n, 1);
    int64_t width = 0;
    grid[width++] = corner;
    placed[corner] = 1;
    int64_t x = corner;
    for (;;) {
        int64_t next = -1;
        for (int64_t j = 0; j < count[x]; j++) {
            int64_t y = near[x * 4 + j];
            if (!placed[y] && (next < 0 || count[y] < count[next])) next = y;
        }
        x = next;
        grid[width++] = x;
        placed[x] = 1;
        if (count[x] == count[corner]) break;
    }
    int64_t len = width;
    for (int64_t r = 1; r < n / width; r++) {
        for (int64_t c = 0; c < width; c++) {
            int64_t above = grid[(r - 1) * width + c];
            for (int64_t j = 0; j < count[above]; j++) {
                int64_t y = near[above * 4 + j];
                if (!placed[y]) {
                    placed[y] = 1;
                    grid[len++] = y;
                    break;
                }
            }
        }
    }
    free(near);
    free(count);
    free(placed);
    return width;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t layout(int64_t rows, int64_t cols, int64_t *seed, int64_t *edges) {
    int64_t n = rows * cols;
    int64_t *label = malloc((size_t)n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) label[i] = i;
    for (int64_t i = n - 1; i >= 1; i--) {
        int64_t j = next_random(seed) % (i + 1);
        int64_t t = label[i];
        label[i] = label[j];
        label[j] = t;
    }
    int64_t m = 0;
    for (int64_t r = 0; r < rows; r++) {
        for (int64_t c = 0; c < cols; c++) {
            int64_t x = label[r * cols + c];
            if (c + 1 < cols) {
                edges[2 * m] = x;
                edges[2 * m + 1] = label[r * cols + c + 1];
                m++;
            }
            if (r + 1 < rows) {
                edges[2 * m] = x;
                edges[2 * m + 1] = label[(r + 1) * cols + c];
                m++;
            }
        }
    }
    for (int64_t i = m - 1; i >= 1; i--) {
        int64_t j = next_random(seed) % (i + 1);
        int64_t a = edges[2 * i], b = edges[2 * i + 1];
        edges[2 * i] = edges[2 * j];
        edges[2 * i + 1] = edges[2 * j + 1];
        edges[2 * j] = a;
        edges[2 * j + 1] = b;
    }
    free(label);
    return m;
}

int main(void) {
    // 18 grids of 50000 nodes, the constraints' most, three of each shape
    // from 1 by 50000 to 200 by 250, labels shuffled and edges in a random
    // order, all drawn before any is answered
    int64_t seed = 3311;
    const int64_t shapes[6][2] = {{1, 50000}, {2, 25000}, {10, 5000}, {50, 1000}, {100, 500}, {200, 250}};
    int64_t *edges[18], ms[18], ns[18];
    int cases = 0;
    for (int round = 0; round < 3; round++) {
        for (int s = 0; s < 6; s++) {
            int64_t rows = shapes[s][0], cols = shapes[s][1];
            ns[cases] = rows * cols;
            edges[cases] = malloc((size_t)(2 * rows * cols) * 2 * sizeof(int64_t));
            ms[cases] = layout(rows, cols, &seed, edges[cases]);
            cases++;
        }
    }
    int64_t check = 0, cells = 0;
    for (int i = 0; i < cases; i++) {
        int64_t *grid = malloc((size_t)ns[i] * sizeof(int64_t));
        int64_t width = construct_grid_layout(ns[i], edges[i], ms[i], grid);
        int64_t total = ns[i] / width * width;
        for (int64_t t = 0; t < total; t++) check = (check * 31 + grid[t] + 1) % 1000000007;
        cells += total;
        free(grid);
        free(edges[i]);
    }
    printf("%d grids of 50000 nodes: %lld cells, checksum %lld\n", cases, (long long)cells, (long long)check);
    return 0;
}

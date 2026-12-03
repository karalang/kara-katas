// Mirror of area.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1000

static int64_t seed = 3195;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t minimum_area(int64_t (*grid)[N], int64_t rows, int64_t cols) {
    int64_t top = rows, bottom = -1, left = cols, right = -1;
    for (int64_t r = 0; r < rows; r++) {
        for (int64_t c = 0; c < cols; c++) {
            if (grid[r][c] == 1) {
                if (r < top) top = r;
                if (r > bottom) bottom = r;
                if (c < left) left = c;
                if (c > right) right = c;
            }
        }
    }
    return (bottom - top + 1) * (right - left + 1);
}

int main(void) {
    int64_t (*grids)[N][N] = calloc(4, sizeof(int64_t[N][N]));
    for (int t = 0; t < 4; t++) {
        for (int k = 0; k < 50 * (t + 1); k++) {
            int64_t r = next_random() % N;
            int64_t c = next_random() % N;
            grids[t][r][c] = 1;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 50; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t area = minimum_area(grids[t], N, N);
            total += area;
            check = (check * 31 + area) % 1000000007;
        }
    }
    printf("4 grids of 1000 by 1000, 50 rounds: area sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(grids);
    return 0;
}

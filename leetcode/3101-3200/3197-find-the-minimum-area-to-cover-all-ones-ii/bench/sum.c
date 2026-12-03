// Mirror of sum.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 30

static int64_t seed = 3197;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t box_area(int64_t (*grid)[N], int64_t top, int64_t bottom, int64_t left, int64_t right) {
    int64_t r1 = bottom + 1, r2 = top - 1, c1 = right + 1, c2 = left - 1;
    for (int64_t r = top; r <= bottom; r++) {
        for (int64_t c = left; c <= right; c++) {
            if (grid[r][c] == 1) {
                r1 = min64(r1, r);
                r2 = max64(r2, r);
                c1 = min64(c1, c);
                c2 = max64(c2, c);
            }
        }
    }
    return r2 < r1 ? 0 : (r2 - r1 + 1) * (c2 - c1 + 1);
}

static int64_t minimum_sum(int64_t (*grid)[N], int64_t rows, int64_t cols) {
    int64_t last_row = rows - 1, last_col = cols - 1;
    int64_t best = INT64_MAX;
    for (int64_t i = 0; i < last_row; i++) {
        int64_t top = box_area(grid, 0, i, 0, last_col);
        int64_t bottom = box_area(grid, i + 1, last_row, 0, last_col);
        for (int64_t j = i + 1; j < last_row; j++)
            best = min64(best, top + box_area(grid, i + 1, j, 0, last_col) + box_area(grid, j + 1, last_row, 0, last_col));
        for (int64_t j = 0; j < last_col; j++) {
            best = min64(best, top + box_area(grid, i + 1, last_row, 0, j) + box_area(grid, i + 1, last_row, j + 1, last_col));
            best = min64(best, box_area(grid, 0, i, 0, j) + box_area(grid, 0, i, j + 1, last_col) + bottom);
        }
    }
    for (int64_t i = 0; i < last_col; i++) {
        int64_t left = box_area(grid, 0, last_row, 0, i);
        int64_t right = box_area(grid, 0, last_row, i + 1, last_col);
        for (int64_t j = i + 1; j < last_col; j++)
            best = min64(best, left + box_area(grid, 0, last_row, i + 1, j) + box_area(grid, 0, last_row, j + 1, last_col));
        for (int64_t j = 0; j < last_row; j++) {
            best = min64(best, left + box_area(grid, 0, j, i + 1, last_col) + box_area(grid, j + 1, last_row, i + 1, last_col));
            best = min64(best, box_area(grid, 0, j, 0, i) + box_area(grid, j + 1, last_row, 0, i) + right);
        }
    }
    return best;
}

int main(void) {
    int64_t (*grids)[N][N] = calloc(4, sizeof(int64_t[N][N]));
    int64_t odds_list[4] = {2, 5, 20, 100};
    for (int t = 0; t < 4; t++) {
        int64_t ones = 0;
        for (int r = 0; r < N; r++)
            for (int c = 0; c < N; c++) {
                grids[t][r][c] = next_random() % odds_list[t] == 0 ? 1 : 0;
                ones += grids[t][r][c];
            }
        while (ones < 3) {
            int64_t r = next_random() % N;
            int64_t c = next_random() % N;
            ones += 1 - grids[t][r][c];
            grids[t][r][c] = 1;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 10; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t area = minimum_sum(grids[t], N, N);
            total += area;
            check = (check * 31 + area) % 1000000007;
        }
    }
    printf("4 grids of 30 by 30, 10 rounds: area sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(grids);
    return 0;
}

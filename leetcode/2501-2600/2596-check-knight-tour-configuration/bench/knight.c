// LeetCode #2596: Check Knight Tour Configuration -- the ★ arm in C,
// benched: the same check and the same workload as knight.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 7

static int check_valid_grid(int64_t grid[N][N]) {
    if (grid[0][0] != 0) return 0;
    int64_t rows[N * N], cols[N * N];
    for (int64_t r = 0; r < N; r++)
        for (int64_t c = 0; c < N; c++) {
            rows[grid[r][c]] = r;
            cols[grid[r][c]] = c;
        }
    for (int64_t step = 1; step < N * N; step++)
        if (llabs(rows[step] - rows[step - 1]) * llabs(cols[step] - cols[step - 1]) != 2) return 0;
    return 1;
}

static int64_t seed = 2596;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t cells[N * N] = {0, 3, 14, 31, 34, 5, 48, 13, 22, 1, 4, 47, 30, 33, 2, 15, 40, 35, 32, 45, 6, 21, 12, 23, 46, 27, 36, 29, 16, 41, 18, 39, 44, 7, 26, 11, 20, 43, 24, 9, 28, 37, 42, 17, 10, 19, 38, 25, 8};
    int64_t grid[N][N];
    for (int r = 0; r < N; r++)
        for (int c = 0; c < N; c++) grid[r][c] = cells[r * N + c];
    int64_t check = 0;
    for (int64_t pass = 0; pass < 2000000; pass++) {
        int64_t a = next_random() % 49, b = next_random() % 49;
        int64_t held = grid[a / 7][a % 7];
        grid[a / 7][a % 7] = grid[b / 7][b % 7];
        grid[b / 7][b % 7] = held;
        int punched = check_valid_grid(grid);
        grid[b / 7][b % 7] = grid[a / 7][a % 7];
        grid[a / 7][a % 7] = held;
        int whole = check_valid_grid(grid);
        check = (check * 7 + (punched ? 2 : 0) + (whole ? 1 : 0) + pass) % 1000000007;
    }
    printf("2000000 passes over one 7 by 7 tour: checksum %lld\n", (long long)check);
    return 0;
}

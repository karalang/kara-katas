#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

#define ROWS 400
#define COLS 250

static int64_t max_points(const int64_t *points, int rows, int cols) {
    int64_t *dp = malloc(sizeof(int64_t) * cols);
    int64_t *next = malloc(sizeof(int64_t) * cols);
    for (int c = 0; c < cols; c++) dp[c] = points[c];
    for (int r = 1; r < rows; r++) {
        int64_t run = dp[0];
        for (int c = 0; c < cols; c++) {
            run = run - 1 > dp[c] ? run - 1 : dp[c];
            next[c] = run;
        }
        run = dp[cols - 1];
        for (int c = cols - 1; c >= 0; c--) {
            run = run - 1 > dp[c] ? run - 1 : dp[c];
            if (run > next[c]) next[c] = run;
        }
        for (int c = 0; c < cols; c++) dp[c] = next[c] + points[(int64_t)r * cols + c];
    }
    int64_t best = dp[0];
    for (int c = 1; c < cols; c++) if (dp[c] > best) best = dp[c];
    free(dp);
    free(next);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1937;
    int64_t *grids = malloc(sizeof(int64_t) * 10 * ROWS * COLS);
    for (int g = 0; g < 10; g++)
        for (int i = 0; i < ROWS * COLS; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            grids[(int64_t)g * ROWS * COLS + i] = (a * 32768 + b) % 100001;
        }
    int64_t check = 0;
    for (int i = 0; i < 500; i++)
        check = (check * 31 + max_points(grids + (check % 10) * ROWS * COLS, ROWS, COLS) + 1) % 1000000007;
    printf("500 calls: checksum %lld\n", (long long)check);
    free(grids);
    return 0;
}

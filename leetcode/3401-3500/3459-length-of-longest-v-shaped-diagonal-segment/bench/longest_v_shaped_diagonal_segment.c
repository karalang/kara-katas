// LeetCode #3459 bench -- C: the star arm (iterative DP
// over cell, direction, turned and phase, directions
// listed clockwise so the turn from d is (d + 1) % 4) on
// 80 random 120x120 grids from the LCG: each cell is 1
// with probability 1/5 and 2 or 0 with probability 2/5
// each, so alternating 2, 0 runs actually occur. The
// checksum folds in each answer.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int64_t DR[4] = {1, 1, -1, -1};
static const int64_t DC[4] = {1, -1, -1, 1};

static int64_t len_of_v_diagonal(const int64_t *grid, int64_t n, int64_t m) {
    if (n == 0 || m == 0) {
        return 0;
    }
    int64_t cells = n * m;
    int64_t *dp = calloc((size_t)(16 * cells), sizeof(int64_t));
    for (int64_t turned = 0; turned < 2; turned++) {
        int64_t t = 1 - turned;
        for (int64_t dir = 0; dir < 4; dir++) {
            int64_t cw = (dir + 1) % 4;
            for (int64_t ri = 0; ri < n; ri++) {
                int64_t r = DR[dir] > 0 ? n - 1 - ri : ri;
                for (int64_t ci = 0; ci < m; ci++) {
                    int64_t c = DC[dir] > 0 ? m - 1 - ci : ci;
                    for (int64_t phase = 0; phase < 2; phase++) {
                        int64_t expected = phase == 0 ? 2 : 0;
                        if (grid[r * m + c] == expected) {
                            int64_t best = 0;
                            int64_t nr = r + DR[dir];
                            int64_t nc = c + DC[dir];
                            if (nr >= 0 && nr < n && nc >= 0 && nc < m) {
                                int64_t v = dp[((t * 4 + dir) * 2 + (1 - phase)) * cells
                                               + nr * m + nc];
                                if (v > best) best = v;
                            }
                            if (t == 0) {
                                int64_t tr = r + DR[cw];
                                int64_t tc = c + DC[cw];
                                if (tr >= 0 && tr < n && tc >= 0 && tc < m) {
                                    int64_t v = dp[((1 * 4 + cw) * 2 + (1 - phase)) * cells
                                                   + tr * m + tc];
                                    if (v > best) best = v;
                                }
                            }
                            dp[((t * 4 + dir) * 2 + phase) * cells + r * m + c]
                                = 1 + best;
                        }
                    }
                }
            }
        }
    }
    int64_t ans = 0;
    for (int64_t r = 0; r < n; r++) {
        for (int64_t c = 0; c < m; c++) {
            if (grid[r * m + c] == 1) {
                if (ans < 1) ans = 1;
                for (int64_t dir = 0; dir < 4; dir++) {
                    int64_t nr = r + DR[dir];
                    int64_t nc = c + DC[dir];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < m) {
                        int64_t v = 1 + dp[((0 * 4 + dir) * 2) * cells + nr * m + nc];
                        if (v > ans) ans = v;
                    }
                }
            }
        }
    }
    free(dp);
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3459;
    int64_t check = 0;
    int64_t *grid = malloc(sizeof(int64_t) * 120 * 120);
    for (int i = 0; i < 80; i++) {
        for (int64_t j = 0; j < 120 * 120; j++) {
            int64_t v = next_random(&seed) % 5;
            grid[j] = v == 0 ? 1 : (v % 2 == 1 ? 2 : 0);
        }
        check = (check * 131 + len_of_v_diagonal(grid, 120, 120)) % 1000000007;
    }
    printf("80 random cases: checksum %lld\n", (long long)check);
    free(grid);
    return 0;
}

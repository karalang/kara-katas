// LeetCode #3276 -- the bench, in C, the same as score.kara: over the
// values, with the rows used as a mask, best[m] the largest score using
// exactly the rows in m.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 100

static int64_t max_score(int64_t grid[10][10], int rows, int cols) {
    int64_t most = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++)
            if (grid[r][c] > most) most = grid[r][c];
    int64_t *holders = calloc(most + 1, sizeof(int64_t));
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) holders[grid[r][c]] |= (int64_t)1 << r;
    int64_t full = (int64_t)1 << rows;
    int64_t *best = malloc(sizeof(int64_t) * full);
    for (int64_t m = 0; m < full; m++) best[m] = -1;
    best[0] = 0;
    for (int64_t v = 1; v <= most; v++) {
        if (holders[v] == 0) continue;
        int64_t *before = malloc(sizeof(int64_t) * full);
        memcpy(before, best, sizeof(int64_t) * full);
        for (int64_t mask = 0; mask < full; mask++) {
            if (before[mask] < 0) continue;
            for (int r = 0; r < rows; r++)
                if ((holders[v] >> r & 1) == 1 && (mask >> r & 1) == 0) {
                    int64_t next = mask | (int64_t)1 << r;
                    if (before[mask] + v > best[next]) best[next] = before[mask] + v;
                }
        }
        free(before);
    }
    int64_t answer = 0;
    for (int64_t m = 0; m < full; m++)
        if (best[m] > answer) answer = best[m];
    free(best);
    free(holders);
    return answer;
}

static int64_t seed = 3276;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 100 grids of 10 by 10, the constraints' most, values from 1 to
    // 100, all drawn before any is answered
    static int64_t grids[COUNT][10][10];
    for (int g = 0; g < COUNT; g++)
        for (int r = 0; r < 10; r++)
            for (int c = 0; c < 10; c++) grids[g][r][c] = 1 + next_random() % 100;
    int64_t total = 0, check = 0;
    for (int g = 0; g < COUNT; g++) {
        int64_t score = max_score(grids[g], 10, 10);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    printf("100 grids of 10 by 10: score sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

// LeetCode #2556 bench, C: the ★ arm (two greedy walks, the first
// zeroing its cells) over 30 grids of 300 by 300, 40 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define GRIDS 30
#define SIZE 300

static int64_t seed = 2556;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static unsigned char grids[GRIDS][SIZE][SIZE];
static unsigned char work[SIZE][SIZE];

static int walk(int i, int j) {
    if (i == SIZE - 1 && j == SIZE - 1) return 1;
    work[i][j] = 0;
    return (i + 1 < SIZE && work[i + 1][j] == 1 && walk(i + 1, j)) ||
           (j + 1 < SIZE && work[i][j + 1] == 1 && walk(i, j + 1));
}

static int is_possible_to_cut_path(unsigned char grid[SIZE][SIZE]) {
    memcpy(work, grid, sizeof work);
    return !walk(0, 0) || !walk(0, 0);
}

int main(void) {
    for (int g = 0; g < GRIDS; g++) {
        for (int i = 0; i < SIZE; i++)
            for (int j = 0; j < SIZE; j++) grids[g][i][j] = next_random() % 100 < 92;
        grids[g][0][0] = 1;
        grids[g][SIZE - 1][SIZE - 1] = 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int g = 0; g < GRIDS; g++) {
            for (int k = 0; k < SIZE / 4; k++) {
                int64_t i = next_random() % SIZE;
                int64_t j = next_random() % SIZE;
                if (0 < i + j && i + j < 2 * SIZE - 2) grids[g][i][j] = 0;
            }
        }
        int64_t start = check % GRIDS;
        for (int64_t i = 0; i < GRIDS; i++) {
            int a = is_possible_to_cut_path(grids[(start + i) % GRIDS]);
            check = (check * 31 + (a ? 2 : 1) + pass) % 1000000007;
        }
    }
    printf("40 passes over 30 grids of 300 by 300: checksum %lld\n", (long long)check);
    return 0;
}

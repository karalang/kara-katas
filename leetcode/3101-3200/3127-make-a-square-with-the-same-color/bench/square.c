// LeetCode #3127 bench -- the ★ arm: each of the four 2 x 2 squares has
// its black cells counted; one change makes it one colour unless it is
// two and two.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool can_make_square(char grid[3][3]) {
    static const int d[4][2] = {{0, 0}, {0, 1}, {1, 0}, {1, 1}};
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 2; j++) {
            int black = 0;
            for (int k = 0; k < 4; k++)
                if (grid[i + d[k][0]][j + d[k][1]] == 'B') black++;
            if (black != 2) return true;
        }
    return false;
}

int main(void) {
    int64_t rounds = 10000;
    static char grids[512][3][3];
    for (int bits = 0; bits < 512; bits++)
        for (int i = 0; i < 3; i++)
            for (int j = 0; j < 3; j++) grids[bits][i][j] = (bits >> (3 * i + j)) & 1 ? 'B' : 'W';
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t bits = 0; bits < 512; bits++)
            if (can_make_square(grids[bits])) check = (check * 31 + (bits + round) % 512 + 1) % 1000000007;
    printf("512 grids, %lld rounds: checksum %lld\n", (long long)rounds, (long long)check);
    return 0;
}

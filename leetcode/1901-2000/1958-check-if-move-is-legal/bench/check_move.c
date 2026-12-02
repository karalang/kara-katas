// LeetCode #1958 bench: 100 random boards built once, each cell free one
// time in 3, then 3 * 10^6 calls of the ★ arm, each on the board, the cell
// and the color the checksum so far picks.

#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>

// from the move, each of the eight directions walked over the other
// color's pieces
static bool check_move(char board[8][8], int64_t r_move, int64_t c_move, char color) {
    char other = color == 'B' ? 'W' : 'B';
    for (int64_t dr = -1; dr < 2; dr++) {
        for (int64_t dc = -1; dc < 2; dc++) {
            if (dr == 0 && dc == 0) continue;
            int64_t r = r_move + dr, c = c_move + dc;
            int64_t passed = 0;
            while (r >= 0 && r < 8 && c >= 0 && c < 8 && board[r][c] == other) {
                r += dr;
                c += dc;
                passed++;
            }
            if (passed > 0 && r >= 0 && r < 8 && c >= 0 && c < 8 && board[r][c] == color) return true;
        }
    }
    return false;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static char boards[100][8][8];

int main(void) {
    int64_t seed = 1958;
    for (int b = 0; b < 100; b++) {
        for (int r = 0; r < 8; r++) {
            for (int c = 0; c < 8; c++) {
                int64_t x = next_random(&seed) % 3;
                boards[b][r][c] = x == 0 ? '.' : x == 1 ? 'B' : 'W';
            }
        }
    }
    int64_t check = 0;
    for (int k = 0; k < 3000000; k++) {
        int64_t cell = check % 64;
        char color = check % 2 == 0 ? 'B' : 'W';
        bool ok = check_move(boards[check % 100], cell / 8, cell % 8, color);
        check = (check * 31 + (ok ? 7 : 3)) % 1000000007;
    }
    printf("3000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

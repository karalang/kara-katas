/*
 * Bench for LeetCode #3665: the star
 * arm on 100 cases generated in the
 * loop. Each case is a 100x100 binary
 * grid with cell values drawn from the
 * LCG seeded 3665 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- a cell a
 * mirror when draw % 3 == 0, row by
 * row, continuing across cases, with
 * the start and destination corners
 * cleared after drawing. Every case
 * runs the full push sweep over both
 * entry tables; there is no early exit,
 * so every case does the full work
 * whether or not many paths survive.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer as check = (check
 * * 131 + ans) % 1000000007 and prints
 * "100 cases: checksum N".
 *
 * The C mirror keeps the grid and the
 * two entry tables in fixed static
 * arrays, where the other mirrors
 * allocate theirs; the sweep itself is
 * the same.
 */

#include <stdio.h>

typedef long long i64;

#define SIDE 100
#define CELLS (SIDE * SIDE)

static i64 grid[SIDE][SIDE];
static i64 right_tab[CELLS];
static i64 down_tab[CELLS];

static i64 unique_paths(void) {
    for (i64 idx = 0; idx < CELLS; idx++) {
        right_tab[idx] = 0;
        down_tab[idx] = 0;
    }
    right_tab[1] = 1;
    down_tab[SIDE] = 1;
    for (i64 i = 0; i < SIDE; i++) {
        for (i64 j = 0; j < SIDE; j++) {
            if (i == 0 && j == 0) continue;
            i64 idx = i * SIDE + j;
            if (grid[i][j] == 1) {
                if (i + 1 < SIDE) {
                    down_tab[idx + SIDE] =
                        (down_tab[idx + SIDE]
                            + right_tab[idx])
                        % 1000000007;
                }
                if (j + 1 < SIDE) {
                    right_tab[idx + 1] =
                        (right_tab[idx + 1]
                            + down_tab[idx])
                        % 1000000007;
                }
            } else {
                i64 ways = (right_tab[idx]
                    + down_tab[idx]) % 1000000007;
                if (j + 1 < SIDE) {
                    right_tab[idx + 1] =
                        (right_tab[idx + 1] + ways)
                        % 1000000007;
                }
                if (i + 1 < SIDE) {
                    down_tab[idx + SIDE] =
                        (down_tab[idx + SIDE] + ways)
                        % 1000000007;
                }
            }
        }
    }
    return (right_tab[CELLS - 1]
        + down_tab[CELLS - 1]) % 1000000007;
}

int main(void) {
    i64 state = 3665;
    i64 check = 0;
    for (i64 c = 0; c < 100; c++) {
        for (i64 i = 0; i < SIDE; i++) {
            for (i64 j = 0; j < SIDE; j++) {
                state = (state * 1103515245
                    + 12345) % 2147483648;
                i64 draw = state / 65536;
                grid[i][j] =
                    draw % 3 == 0 ? 1 : 0;
            }
        }
        grid[0][0] = 0;
        grid[SIDE - 1][SIDE - 1] = 0;
        i64 ans = unique_paths();
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("100 cases: checksum %lld\n",
        check);
    return 0;
}

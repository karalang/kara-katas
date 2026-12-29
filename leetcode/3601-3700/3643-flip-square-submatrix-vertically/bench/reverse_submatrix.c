/*
 * Bench for LeetCode #3643: the star arm on
 * 1000 queries, each a 50x50 grid at the
 * constraint ceiling (m = n = 50, the largest
 * the constraints allow), generated in the
 * loop from the LCG seeded 3643 -- state =
 * (state * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing across
 * queries. Each query draws 2500 values
 * uniform in 1..100, inside the constraint
 * range, then flips the whole grid as the
 * square at x = y = 0 with k = 50, the largest
 * square that fits, so the two row pointers
 * swap 25 row pairs of 50 cells on every
 * query. Generation is inside the timed region
 * for every implementation. The sink folds
 * every output cell in row-major order as
 * check = (check * 131 + ans) % 1000000007
 * and prints "1000 cases: checksum N".
 *
 * C has no nested vectors, so the grid is a
 * flat 50x50 array and the clone is a memcpy;
 * the two row pointers and their cell swaps
 * are the star arm's.
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

#define SIDE 50

static void reverse_submatrix(const i64 *grid,
        i64 x, i64 y, i64 k, i64 *out) {
    memcpy(out, grid,
        SIDE * SIDE * sizeof(i64));
    i64 top = x;
    i64 bottom = x + k - 1;
    while (top < bottom) {
        for (i64 j = y; j < y + k; j++) {
            i64 tmp = out[top * SIDE + j];
            out[top * SIDE + j] =
                out[bottom * SIDE + j];
            out[bottom * SIDE + j] = tmp;
        }
        top++;
        bottom--;
    }
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *grid =
        malloc(SIDE * SIDE * sizeof(i64));
    i64 *out =
        malloc(SIDE * SIDE * sizeof(i64));
    i64 state = 3643;
    i64 check = 0;
    for (int q = 0; q < 1000; q++) {
        for (i64 i = 0; i < SIDE * SIDE; i++) {
            grid[i] =
                1 + next_random(&state) % 100;
        }
        reverse_submatrix(grid, 0, 0, 50, out);
        for (i64 i = 0; i < SIDE * SIDE; i++) {
            check = (check * 131 + out[i])
                % 1000000007LL;
        }
    }
    printf("1000 cases: checksum %lld\n",
        (long long)check);
    free(grid);
    free(out);
    return 0;
}

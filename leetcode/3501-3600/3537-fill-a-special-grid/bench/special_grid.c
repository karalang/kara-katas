// LeetCode #3537 bench -- C: the star
// arm (recursive quadrant fill with a
// running value) on 8 grids of order
// n = 10, each 1024 by 1024. Every grid
// is built fresh inside the timed
// region -- there is no other input to
// generate, the order is the whole
// input -- and the checksum folds in
// every cell in row-major order, then
// the side length, per grid. C keeps
// the grid in one flat static array
// instead of a vector of row vectors;
// the fill order and the fold are
// identical, so the sink matches.
#include <stdio.h>
#include <string.h>

#define SIZE 1024

static int grid[SIZE][SIZE];

static void fill_quadrant(int row, int col,
                          int size,
                          long long *value) {
    if (size == 1) {
        grid[row][col] = (int)*value;
        *value += 1;
    } else {
        int half = size / 2;
        // Top-right, bottom-right,
        // bottom-left, top-left.
        fill_quadrant(row, col + half, half,
                      value);
        fill_quadrant(row + half, col + half,
                      half, value);
        fill_quadrant(row + half, col, half,
                      value);
        fill_quadrant(row, col, half, value);
    }
}

static long long fold_grid(long long check) {
    long long folded = check;
    for (int row = 0; row < SIZE; row++) {
        for (int col = 0; col < SIZE; col++) {
            folded = (folded * 131
                      + grid[row][col])
                     % 1000000007;
        }
    }
    return (folded * 131 + SIZE) % 1000000007;
}

int main(void) {
    long long check = 0;
    for (int rep = 0; rep < 8; rep++) {
        memset(grid, 0, sizeof(grid));
        long long value = 0;
        fill_quadrant(0, 0, SIZE, &value);
        check = fold_grid(check);
    }
    printf("8 grids: checksum %lld\n", check);
    return 0;
}

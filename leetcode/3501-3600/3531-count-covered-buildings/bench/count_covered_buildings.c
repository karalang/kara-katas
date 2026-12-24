// LeetCode #3531 bench -- C: the star arm
// (row and column extents in arrays) on
// 40 cities of n = 1000 with 50000
// buildings each. Buildings are placed
// by a coprime-step permutation of the
// 1000000 cells: cell (start + i *
// 99991) % 1000000 for i in 0..50000,
// with start drawn per city from the LCG
// (seed 3531); 99991 is coprime to
// 1000000, so the cells are distinct.
// Generation is inside the timed region.
// The checksum folds in each city's
// covered count. Buildings live in two
// flat coordinate arrays.
#include <stdio.h>

#define N 1000
#define BUILDINGS 50000

static int xs[BUILDINGS];
static int ys[BUILDINGS];
static int row_min[N + 1];
static int row_max[N + 1];
static int col_min[N + 1];
static int col_max[N + 1];

static long long count_covered_buildings(void) {
    for (int i = 0; i <= N; i++) {
        row_min[i] = N + 1;
        row_max[i] = 0;
        col_min[i] = N + 1;
        col_max[i] = 0;
    }
    for (int i = 0; i < BUILDINGS; i++) {
        int x = xs[i];
        int y = ys[i];
        if (y < row_min[x])
            row_min[x] = y;
        if (y > row_max[x])
            row_max[x] = y;
        if (x < col_min[y])
            col_min[y] = x;
        if (x > col_max[y])
            col_max[y] = x;
    }
    long long covered = 0;
    for (int i = 0; i < BUILDINGS; i++) {
        int x = xs[i];
        int y = ys[i];
        if (row_min[x] < y && y < row_max[x]
            && col_min[y] < x
            && x < col_max[y])
            covered += 1;
    }
    return covered;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check,
                             long long answer) {
    return (check * 131 + answer + 1) % 1000000007;
}

int main(void) {
    long long seed = 3531;
    long long check = 0;
    for (int city = 0; city < 40; city++) {
        long long start =
            next_random(&seed) % 1000000;
        for (int i = 0; i < BUILDINGS; i++) {
            long long cell =
                (start + (long long)i * 99991)
                % 1000000;
            xs[i] = (int)(cell / 1000 + 1);
            ys[i] = (int)(cell % 1000 + 1);
        }
        check = fold_answer(
            check, count_covered_buildings());
    }
    printf("40 cities: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2387 bench -- C: the star arm (binary search the
   value, per-row upper-bound counts) queried 200 times on one
   499x499 row-sorted grid built from the LCG: each row starts at
   a value under 1000 and steps up by under 2000 per column. The
   grid is one flat static array where the others allocate a
   vector per row. */
#include <stdio.h>

#define SIDE 499

static long long grid[SIDE][SIDE];

static long long count_le(long long row, long long x) {
    long long lo = 0;
    long long hi = SIDE;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (grid[row][mid] <= x) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static long long matrix_median(void) {
    long long k = (SIDE * SIDE + 1) / 2;
    long long lo = grid[0][0];
    long long hi = grid[0][SIDE - 1];
    for (long long i = 1; i < SIDE; i++) {
        if (grid[i][0] < lo) lo = grid[i][0];
        if (grid[i][SIDE - 1] > hi) hi = grid[i][SIDE - 1];
    }
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        long long count = 0;
        for (long long i = 0; i < SIDE; i++) {
            count += count_le(i, mid);
        }
        if (count >= k) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2387;
    for (long long i = 0; i < SIDE; i++) {
        long long value = next_random(&seed) % 1000;
        for (long long j = 0; j < SIDE; j++) {
            if (j > 0) value += next_random(&seed) % 2000;
            grid[i][j] = value;
        }
    }
    long long check = 0;
    for (int q = 0; q < 200; q++) {
        long long got = matrix_median();
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 queries on a 499x499 grid: checksum %lld\n", check);
    return 0;
}

// LeetCode #3446 bench -- C: the star arm
// (group cells by diagonal d = i - j, sort each
// diagonal -- non-increasing for d >= 0,
// non-decreasing for d < 0 -- write it back) on
// 25 random 160x160 matrices from the LCG,
// values -10000..10000. The checksum folds in
// every output cell + 100000, row-major.
// Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static int cmp_asc(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static int cmp_desc(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x < y) - (x > y);
}

static void sort_matrix(long long *grid, long long n, long long *diag) {
    for (long long d = 1 - n; d < n; d++) {
        long long i0 = d > 0 ? d : 0;
        long long j0 = i0 - d;
        long long len = n - (i0 > j0 ? i0 : j0);
        for (long long k = 0; k < len; k++) {
            diag[k] = grid[(i0 + k) * n + (j0 + k)];
        }
        qsort(diag, (size_t)len, sizeof(long long),
              d >= 0 ? cmp_desc : cmp_asc);
        for (long long k = 0; k < len; k++) {
            grid[(i0 + k) * n + (j0 + k)] = diag[k];
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3446;
    long long check = 0;
    long long *grid = malloc(160 * 160 * sizeof(long long));
    long long *diag = malloc(160 * sizeof(long long));
    for (int c = 0; c < 25; c++) {
        for (long long i = 0; i < 160 * 160; i++) {
            grid[i] = next_random(&seed) % 20001 - 10000;
        }
        sort_matrix(grid, 160, diag);
        for (long long i = 0; i < 160 * 160; i++) {
            check = (check * 131 + grid[i] + 100000) % 1000000007LL;
        }
    }
    free(grid);
    free(diag);
    printf("25 queries: checksum %lld\n", check);
    return 0;
}

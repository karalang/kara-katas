/* LeetCode #2371 bench -- C: the star arm (sort cells by value,
   rank = max(row_max, col_max) + 1) on 20000 random cases from the
   LCG: grids 1..12 by 1..12 holding a shuffled 1..m*n. The grid,
   cells and answer live in fixed stack arrays where the others
   allocate a vector of vectors per case. */
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long value, r, c;
} Cell;

static int by_value(const void *a, const void *b) {
    long long x = ((const Cell *)a)->value;
    long long y = ((const Cell *)b)->value;
    return (x > y) - (x < y);
}

static void minimize_maximum(long long *grid, long long m, long long n,
                             long long *ans) {
    Cell cells[144];
    long long row_max[12] = {0};
    long long col_max[12] = {0};
    for (long long r = 0; r < m; r++)
        for (long long c = 0; c < n; c++)
            cells[r * n + c] = (Cell){grid[r * n + c], r, c};
    qsort(cells, (size_t)(m * n), sizeof(Cell), by_value);
    for (long long i = 0; i < m * n; i++) {
        long long r = cells[i].r, c = cells[i].c;
        long long best = row_max[r] > col_max[c] ? row_max[r] : col_max[c];
        ans[r * n + c] = best + 1;
        row_max[r] = best + 1;
        col_max[c] = best + 1;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2371;
    long long check = 0;
    for (int cs = 0; cs < 20000; cs++) {
        long long m = 1 + next_random(&seed) % 12;
        long long n = 1 + next_random(&seed) % 12;
        long long k = m * n;
        long long vals[144], ans[144];
        for (long long i = 0; i < k; i++) vals[i] = i + 1;
        for (long long i = k - 1; i > 0; i--) {
            long long j = next_random(&seed) % (i + 1);
            long long t = vals[i];
            vals[i] = vals[j];
            vals[j] = t;
        }
        minimize_maximum(vals, m, n, ans);
        for (long long i = 0; i < k; i++)
            check = (check * 131 + ans[i]) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}

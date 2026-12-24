// LeetCode #3417 bench -- C: the star arm (index
// arithmetic over the even zigzag positions) on 60
// grids from the LCG, each 300x300 with values
// 1..2500, held flat in row-major order. That is far
// beyond the constraint maximum of 50x50 -- bench
// only, so the traversal itself is measurable. The
// checksum folds in each answer's length, then each
// kept value. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long m = 300, n = 300;
    long long *grid = malloc(m * n * sizeof(long long));
    long long *ans = malloc(((m * n + 1) / 2) * sizeof(long long));
    long long seed = 3417;
    long long check = 0;
    for (int g = 0; g < 60; g++) {
        for (long long i = 0; i < m * n; i++) {
            grid[i] = 1 + next_random(&seed) % 2500;
        }
        long long kept = 0;
        for (long long p = 0; p < m * n; p += 2) {
            long long r = p / n;
            long long off = p % n;
            long long c = (r % 2 == 0) ? off : n - 1 - off;
            ans[kept++] = grid[r * n + c];
        }
        check = (check * 131 + kept) % 1000000007;
        for (long long i = 0; i < kept; i++) {
            check = (check * 131 + ans[i]) % 1000000007;
        }
    }
    free(grid);
    free(ans);
    printf("60 grids: checksum %lld\n", check);
    return 0;
}

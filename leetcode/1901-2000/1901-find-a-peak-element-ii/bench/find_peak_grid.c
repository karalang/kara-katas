// LeetCode #1901: Find a Peak Element II --
// the bench in C: the ★ arm over 100000 calls on 20 grids of 500 by 500,
// each row 200 above the one before it or, in every second grid, below it,
// built once, each call's grid drawn from the checksum so far.
#include <stdint.h>
#include <stdio.h>

#define M 500
#define N 500

static void find_peak_grid(int64_t mat[][N], int64_t m, int64_t n, int64_t out[2]) {
    int64_t lo = 0, hi = m - 1;
    for (;;) {
        int64_t mid = (lo + hi) / 2;
        int64_t *row = mat[mid];
        int64_t j = 0;
        for (int64_t k = 1; k < n; k++)
            if (row[k] > row[j])
                j = k;
        if (mid > lo && mat[mid - 1][j] > row[j])
            hi = mid - 1;
        else if (mid < hi && mat[mid + 1][j] > row[j])
            lo = mid + 1;
        else {
            out[0] = mid;
            out[1] = j;
            return;
        }
    }
}

static int64_t seed = 1901;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t grids[20][M][N];

int main(void) {
    for (int g = 0; g < 20; g++)
        for (int i = 0; i < M; i++)
            for (int j = 0; j < N; j++) {
                int64_t base = (g % 2 == 0 ? i : 499 - i) * 200;
                int64_t v = base + 1 + next_random() % 199;
                while ((i > 0 && grids[g][i - 1][j] == v) || (j > 0 && grids[g][i][j - 1] == v))
                    v = base + 1 + next_random() % 199;
                grids[g][i][j] = v;
            }
    int64_t check = 0;
    for (int64_t call = 0; call < 100000; call++) {
        int64_t p[2];
        find_peak_grid(grids[(check * 7 + call) % 20], M, N, p);
        check = (check * 31 + p[0] * 500 + p[1]) % 1000000007;
    }
    printf("100000 calls: checksum %lld\n", (long long)check);
    return 0;
}

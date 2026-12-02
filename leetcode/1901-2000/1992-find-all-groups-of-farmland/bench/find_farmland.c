// LeetCode #1992 bench: ten 300 by 300 grids of up to 3000 random
// rectangles of land, sides up to 20, drawn once; then 600 calls of the ★
// arm, each on the grid the checksum so far picks, the groups folded into
// the checksum in the order found.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { M = 300, N = 300 };

// the groups written to `out`, four numbers each; their count returned
static int find_farmland(const int64_t land[M][N], int64_t *out) {
    // the grid scanned row by row; the first cell of a group met is its
    // top left corner, as the groups are rectangles, and the group runs
    // down and right from it while the land does. Its cells are marked
    // seen, so no other cell of it starts a group
    bool (*seen)[N] = calloc(M, sizeof *seen);
    int count = 0;
    for (int r = 0; r < M; r++) {
        for (int c = 0; c < N; c++) {
            if (land[r][c] == 0 || seen[r][c]) continue;
            int bottom = r;
            while (bottom + 1 < M && land[bottom + 1][c] == 1) bottom++;
            int right = c;
            while (right + 1 < N && land[r][right + 1] == 1) right++;
            for (int i = r; i <= bottom; i++)
                for (int j = c; j <= right; j++) seen[i][j] = true;
            int64_t *g = out + 4 * count++;
            g[0] = r;
            g[1] = c;
            g[2] = bottom;
            g[3] = right;
        }
    }
    free(seen);
    return count;
}

static int64_t seed = 1992;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

// a 300 by 300 grid with up to 3000 random rectangles of land placed where
// each would touch no other, sides up to 20
static void random_land(int64_t land[M][N]) {
    for (int i = 0; i < M; i++)
        for (int j = 0; j < N; j++) land[i][j] = 0;
    for (int t = 0; t < 3000; t++) {
        int64_t r = next_random() % M;
        int64_t c = next_random() % N;
        int64_t h = 1 + next_random() % 20;
        int64_t w = 1 + next_random() % 20;
        int64_t r2 = min64(r + h - 1, M - 1), c2 = min64(c + w - 1, N - 1);
        bool clear = true;
        for (int64_t i = max64(r - 1, 0); i < min64(r2 + 2, M); i++)
            for (int64_t j = max64(c - 1, 0); j < min64(c2 + 2, N); j++)
                if (land[i][j] == 1) clear = false;
        if (clear)
            for (int64_t i = r; i <= r2; i++)
                for (int64_t j = c; j <= c2; j++) land[i][j] = 1;
    }
}

int main(void) {
    static int64_t grids[10][M][N];
    static int64_t out[4 * M * N];
    for (int s = 0; s < 10; s++) random_land(grids[s]);
    int64_t check = 0;
    for (int call = 0; call < 600; call++) {
        int count = find_farmland(grids[check % 10], out);
        for (int k = 0; k < 4 * count; k++) check = (check * 31 + out[k] + 1) % 1000000007;
    }
    printf("600 calls: checksum %lld\n", (long long)check);
    return 0;
}

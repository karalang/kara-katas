// LeetCode #3225 -- each column ends up black down to some height, and a
// white cell scores when a neighbouring column is black at its row, so
// column j scores its cells from its own height down to the taller of
// its neighbours. Read that as the larger of two runs, one paid by the
// left neighbour and one by the right, and keep one of them: a column
// at height h is open while it has not been paid from the left, and
// paid once it has, and only an open column takes the run its right
// neighbour pays. One step per pair of neighbouring heights. O(n^3)
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { N = 100 };

static int64_t max2(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t maximum_score(int64_t grid[N][N], int n) {
    static int64_t above[N][N + 1];
    for (int j = 0; j < n; j++) {
        above[j][0] = 0;
        for (int i = 0; i < n; i++) above[j][i + 1] = above[j][i] + grid[i][j];
    }
    int64_t *open = calloc(n + 1, sizeof(int64_t)), *paid = calloc(n + 1, sizeof(int64_t));
    for (int j = 0; j < n - 1; j++) {
        int64_t *next_open = calloc(n + 1, sizeof(int64_t)), *next_paid = calloc(n + 1, sizeof(int64_t));
        for (int next = 0; next <= n; next++) {
            for (int h = 0; h <= n; h++) {
                if (next > h) {
                    int64_t right = above[j][next] - above[j][h];
                    next_open[next] = max2(max2(next_open[next], open[h] + right), paid[h]);
                } else {
                    int64_t left = above[j + 1][h] - above[j + 1][next];
                    int64_t before = max2(open[h], paid[h]);
                    next_paid[next] = max2(next_paid[next], before + left);
                    next_open[next] = max2(next_open[next], before);
                }
            }
        }
        free(open);
        free(paid);
        open = next_open;
        paid = next_paid;
    }
    int64_t best = 0;
    for (int h = 0; h <= n; h++) best = max2(best, max2(open[h], paid[h]));
    free(open);
    free(paid);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t draw(int64_t top, int64_t *seed) {
    int64_t a = next_random(seed);
    return (a * 32768 + next_random(seed)) % (top + 1);
}

int main(void) {
    int64_t seed = 3225;
    static int64_t grids[8][N][N];
    for (int g = 0; g < 8; g++)
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++) grids[g][i][j] = draw(1000000000, &seed);
    int64_t total = 0, check = 0;
    for (int r = 0; r < 3; r++) {
        for (int g = 0; g < 8; g++) {
            int64_t score = maximum_score(grids[g], N);
            total += score;
            check = (check * 31 + score) % 1000000007;
        }
    }
    printf("8 grids of 100 x 100, 3 rounds: score sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

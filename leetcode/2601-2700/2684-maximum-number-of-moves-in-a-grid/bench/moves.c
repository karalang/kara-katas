// LeetCode #2684: Maximum Number of Moves in a Grid -- benchmark. The ★
// arm's walk: the rows the walk can stand on carried a column at a time.
// The same workload as moves.kara, moves.rs, go-seq/main.go and moves.py.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define M 300
#define N 300

static int64_t grid[M][N];

static int64_t max_moves(void) {
    bool here[M], next[M];
    for (int r = 0; r < M; r++) here[r] = true;
    int64_t moves = 0;
    for (int c = 0; c < N - 1; c++) {
        memset(next, 0, sizeof next);
        bool any = false;
        for (int r = 0; r < M; r++) {
            if (here[r]) {
                for (int nr = r - 1; nr <= r + 1; nr++) {
                    if (nr >= 0 && nr < M && grid[nr][c + 1] > grid[r][c]) {
                        next[nr] = true;
                        any = true;
                    }
                }
            }
        }
        if (!any) break;
        memcpy(here, next, sizeof here);
        moves++;
    }
    return moves;
}

static int64_t seed = 2684;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    for (int r = 0; r < M; r++)
        for (int c = 0; c < N; c++) grid[r][c] = 4 * (int64_t)c + next_random() % 6;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 600; pass++) {
        for (int k = 0; k < 300; k++) {
            int64_t r = next_random() % M;
            int64_t c = next_random() % N;
            grid[r][c] = 4 * c + next_random() % 6;
        }
        check = (check * 1009 + max_moves() + pass) % 1000000007;
    }
    printf("600 passes over a 300 by 300 grid: checksum %lld\n", (long long)check);
    return 0;
}

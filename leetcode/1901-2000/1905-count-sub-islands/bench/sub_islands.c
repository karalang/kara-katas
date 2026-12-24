// LeetCode #1905 bench -- C: the star arm (depth-first flood of each
// island of grid2 with an explicit stack) on 100 rounds of 200x200
// grid pairs, each cell land with probability 1/2 from the LCG.
#include <stdio.h>
#include <string.h>

#define N 200

static unsigned char grid1[N][N];
static unsigned char grid2[N][N];
static unsigned char seen[N][N];
static int stack[N * N];

int main(void) {
    static const int steps[4][2] = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
    long long seed = 1905;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (int g = 0; g < 2; g++) {
            for (int r = 0; r < N; r++) {
                for (int c = 0; c < N; c++) {
                    seed = (seed * 1103515245 + 12345) % 2147483648;
                    unsigned char cell = (unsigned char)((seed / 65536) % 2);
                    if (g == 0) {
                        grid1[r][c] = cell;
                    } else {
                        grid2[r][c] = cell;
                    }
                }
            }
        }
        memset(seen, 0, sizeof seen);
        long long count = 0;
        for (int r = 0; r < N; r++) {
            for (int c = 0; c < N; c++) {
                if (grid2[r][c] == 0 || seen[r][c]) {
                    continue;
                }
                int sub = 1;
                int top = 0;
                seen[r][c] = 1;
                stack[top++] = r * N + c;
                while (top > 0) {
                    int cur = stack[--top];
                    int x = cur / N;
                    int y = cur % N;
                    if (grid1[x][y] == 0) {
                        sub = 0;
                    }
                    for (int s = 0; s < 4; s++) {
                        int nr = x + steps[s][0];
                        int nc = y + steps[s][1];
                        if (nr < 0 || nc < 0 || nr >= N || nc >= N) {
                            continue;
                        }
                        if (grid2[nr][nc] == 1 && !seen[nr][nc]) {
                            seen[nr][nc] = 1;
                            stack[top++] = nr * N + nc;
                        }
                    }
                }
                if (sub) {
                    count++;
                }
            }
        }
        check = (check * 131 + count) % 1000000007;
    }
    printf("100 rounds of 200x200 grids: checksum %lld\n", check);
    return 0;
}

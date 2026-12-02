// LeetCode #1926: Nearest Exit from Entrance in Maze -- bench: the ★ arm
// over 20 mazes of 100 by 100 built once, 4000 calls
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define N 100

// C has no growable queue: a ring of `rows * cols` entries, as each cell
// is queued at most once
typedef struct { int64_t r, c, d; } Item;

static int64_t nearest_exit(char maze[N][N], int64_t rows, int64_t cols, int64_t er, int64_t ec) {
    char *seen = calloc(rows * cols, 1);
    Item *queue = malloc(rows * cols * sizeof(Item));
    int64_t head = 0, tail = 0, ans = -1;
    static const int64_t dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    seen[er * cols + ec] = 1;
    queue[tail++] = (Item){er, ec, 0};
    while (head < tail && ans < 0) {
        Item it = queue[head++];
        for (int k = 0; k < 4; k++) {
            int64_t nr = it.r + dr[k], nc = it.c + dc[k];
            if (nr < 0 || nc < 0 || nr >= rows || nc >= cols) continue;
            if (maze[nr][nc] == '+' || seen[nr * cols + nc]) continue;
            if (nr == 0 || nc == 0 || nr == rows - 1 || nc == cols - 1) { ans = it.d + 1; break; }
            seen[nr * cols + nc] = 1;
            queue[tail++] = (Item){nr, nc, it.d + 1};
        }
    }
    free(seen);
    free(queue);
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static char mazes[20][N][N];

int main(void) {
    int64_t seed = 1926;
    for (int t = 0; t < 20; t++) {
        for (int r = 0; r < N; r++)
            for (int c = 0; c < N; c++) {
                int border = r == 0 || c == 0 || r == 99 || c == 99;
                mazes[t][r][c] = (border || next_random(&seed) % 10 < 3) ? '+' : '.';
            }
        int64_t gap = 1 + next_random(&seed) % 98;
        mazes[t][99][gap] = '.';
        mazes[t][98][gap] = '.';
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 4000; i++) {
        int64_t t = (check + i) % 20;
        int64_t r = 1 + (check + 7 * i) % 98;
        int64_t c = 1 + (check / 98 + 13 * i) % 98;
        int64_t got = mazes[t][r][c] == '.' ? nearest_exit(mazes[t], N, N, r, c) : 0;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("4000 calls: checksum %lld\n", (long long)check);
    return 0;
}

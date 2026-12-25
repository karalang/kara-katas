// LeetCode #3552 bench -- C: the
// star arm (0-1 BFS with a deque,
// per-letter portal lists, each
// letter teleporting at most once)
// on 200 grids of 120x120 generated
// in the loop from the LCG (seed
// 3552). Each cell draws once: 15
// draws in 100 are walls, 2 are
// portals with the letter taken
// from the draw over 'A'..'Z', the
// rest are open; the start and goal
// cells are forced open after their
// draws. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check
// * 131 + got + 2) % 1000000007.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SIZE 120
#define CELLS (SIZE * SIZE)

static char grid[SIZE][SIZE + 1];
static long long dist[CELLS];
static int portals[26][CELLS];
static int portal_count[26];
/* Deque as a linear buffer with headroom
   both ways: teleport targets are pushed
   at the front (at most one push per
   portal cell, each letter closing once)
   and walked-to cells at the back. */
static int deque_buf[8 * CELLS];

static long long min_moves(void) {
    memset(portal_count, 0,
           sizeof(portal_count));
    for (int i = 0; i < SIZE; i++) {
        for (int j = 0; j < SIZE; j++) {
            char ch = grid[i][j];
            if (ch >= 'A' && ch <= 'Z')
                portals[ch - 'A']
                    [portal_count[ch - 'A']++]
                    = i * SIZE + j;
        }
    }
    for (int u = 0; u < CELLS; u++)
        dist[u] = -1;
    dist[0] = 0;
    int used[26] = {0};
    int head = 2 * CELLS;
    int tail = 2 * CELLS;
    deque_buf[tail++] = 0;
    static const int dr[4] = {-1, 1, 0, 0};
    static const int dc[4] = {0, 0, -1, 1};
    while (head < tail) {
        int u = deque_buf[head++];
        long long d = dist[u];
        if (u == CELLS - 1)
            return d;
        int i = u / SIZE;
        int j = u % SIZE;
        char ch = grid[i][j];
        if (ch >= 'A' && ch <= 'Z'
                && !used[ch - 'A']) {
            used[ch - 'A'] = 1;
            for (int k = 0;
                 k < portal_count[ch - 'A'];
                 k++) {
                int v = portals[ch - 'A'][k];
                if (dist[v] < 0 || dist[v] > d) {
                    dist[v] = d;
                    deque_buf[--head] = v;
                }
            }
        }
        for (int t = 0; t < 4; t++) {
            int x = i + dr[t];
            int y = j + dc[t];
            if (x >= 0 && x < SIZE && y >= 0
                    && y < SIZE
                    && grid[x][y] != '#') {
                int v = x * SIZE + y;
                if (dist[v] < 0
                        || dist[v] > d + 1) {
                    dist[v] = d + 1;
                    if (tail >= 8 * CELLS) {
                        fprintf(stderr,
                            "deque overflow\n");
                        exit(1);
                    }
                    deque_buf[tail++] = v;
                }
            }
        }
    }
    return dist[CELLS - 1];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3552;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        for (int i = 0; i < SIZE; i++) {
            for (int j = 0; j < SIZE; j++) {
                long long r =
                    next_random(&seed);
                char ch = '.';
                if (r % 100 < 15)
                    ch = '#';
                else if (r % 100 < 17)
                    ch = (char)('A'
                        + (r / 100) % 26);
                if ((i == 0 && j == 0)
                        || (i == SIZE - 1
                            && j == SIZE - 1))
                    ch = '.';
                grid[i][j] = ch;
            }
            grid[i][SIZE] = '\0';
        }
        long long got = min_moves();
        check = (check * 131 + got + 2)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}

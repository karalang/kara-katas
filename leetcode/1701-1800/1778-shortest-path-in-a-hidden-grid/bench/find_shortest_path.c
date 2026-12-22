// LeetCode #1778 bench -- C: the star arm on 20 rounds of a
// 200x200 random grid (25% blocked, LCG), start (0, 0), target
// (199, 199). Exploration goes through the GridMaster alone
// (can_move/move/is_target); the discovered map and BFS distances
// are flat arrays over relative coordinates offset by +200 (the
// C idiom for the bounded coordinate range), reset each round.
#include <stdio.h>
#include <string.h>

#define N 200
#define OFF 200
#define W 401

static int grid[N][N];
static int mr, mc;
static signed char discovered[W][W];
static int dist[W][W];
static int stack_r[N * N], stack_c[N * N], stack_k[N * N];
static int queue_r[N * N], queue_c[N * N];

static int can_move(char dir) {
    int nr = mr, nc = mc;
    if (dir == 'U') nr--;
    if (dir == 'D') nr++;
    if (dir == 'L') nc--;
    if (dir == 'R') nc++;
    return nr >= 0 && nr < N && nc >= 0 && nc < N && grid[nr][nc] != 0;
}

static int move_dir(char dir) {
    if (!can_move(dir)) return 0;
    if (dir == 'U') mr--;
    if (dir == 'D') mr++;
    if (dir == 'L') mc--;
    if (dir == 'R') mc++;
    return 1;
}

static int is_target(void) { return grid[mr][mc] == 2; }

static int find_shortest_path(void) {
    static const char dirs[4] = {'U', 'D', 'L', 'R'};
    static const int dr[4] = {-1, 1, 0, 0};
    static const int dc[4] = {0, 0, -1, 1};
    mr = 0;
    mc = 0;
    for (int r = 0; r < N; r++)
        for (int c = 0; c < N; c++)
            if (grid[r][c] == -1) { mr = r; mc = c; }
    memset(discovered, 0, sizeof discovered);
    discovered[OFF][OFF] = 1;
    int tr = 0, tc = 0, found = 0;
    int sp = 0;
    stack_r[sp] = 0; stack_c[sp] = 0; stack_k[sp] = 0; sp++;
    int cr = 0, cc = 0;
    while (sp > 0) {
        int r = stack_r[sp - 1], c = stack_c[sp - 1], k = stack_k[sp - 1];
        if (k < 4) {
            stack_k[sp - 1]++;
            int nr = r + dr[k], nc = c + dc[k];
            if (!discovered[nr + OFF][nc + OFF] && can_move(dirs[k])) {
                move_dir(dirs[k]);
                cr = nr; cc = nc;
                int cell = is_target() ? 2 : 1;
                discovered[nr + OFF][nc + OFF] = (signed char)cell;
                if (cell == 2) { tr = nr; tc = nc; found = 1; }
                stack_r[sp] = nr; stack_c[sp] = nc; stack_k[sp] = 0; sp++;
            }
        } else {
            sp--;
            if (sp > 0) {
                int pr = stack_r[sp - 1], pc = stack_c[sp - 1];
                for (int k2 = 0; k2 < 4; k2++)
                    if (cr + dr[k2] == pr && cc + dc[k2] == pc)
                        move_dir(dirs[k2]);
                cr = pr; cc = pc;
            }
        }
    }
    if (!found) return -1;
    for (int i = 0; i < W; i++)
        for (int j = 0; j < W; j++)
            dist[i][j] = -1;
    dist[OFF][OFF] = 0;
    int qh = 0, qt = 0;
    queue_r[qt] = 0; queue_c[qt] = 0; qt++;
    while (qh < qt) {
        int r = queue_r[qh], c = queue_c[qh];
        qh++;
        int d = dist[r + OFF][c + OFF];
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (discovered[nr + OFF][nc + OFF] && dist[nr + OFF][nc + OFF] < 0) {
                if (nr == tr && nc == tc) return d + 1;
                dist[nr + OFF][nc + OFF] = d + 1;
                queue_r[qt] = nr; queue_c[qt] = nc; qt++;
            }
        }
    }
    return -1;
}

int main(void) {
    long long seed = 1778;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        for (int r = 0; r < N; r++) {
            for (int c = 0; c < N; c++) {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                grid[r][c] = ((seed / 65536) % 100 < 25) ? 0 : 1;
            }
        }
        grid[0][0] = -1;
        grid[199][199] = 2;
        int ans = find_shortest_path();
        check = (check * 131 + ans + 2) % 1000000007;
    }
    printf("20 rounds of 200x200 random grid: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2617 bench -- C: the star arm's breadth-first
 * search, with the unvisited sets kept as disjoint-set
 * "next unvisited" pointers per row and per column (the
 * C stand-in for the sorted sets): find_row(i, x) is the
 * smallest unvisited column at or after x in row i, or
 * the sentinel N, and removing a cell unions it to its
 * successor in both its row and its column, so every
 * cell is taken once. 24 random grids of 128 by 128
 * from the LCG at seed 2617, values 0..24 drawn row by
 * row, each grid's dimensions and answer folded into
 * the checksum. */

#include <stdint.h>
#include <stdio.h>

#define N 128

static int grid[N][N];
static int dist[N][N];
static int row_next[N][N + 1];
static int col_next[N][N + 1];

static int find_row(int i, int x) {
    int root = x;
    while (row_next[i][root] != root) root = row_next[i][root];
    while (row_next[i][x] != x) {
        int nxt = row_next[i][x];
        row_next[i][x] = root;
        x = nxt;
    }
    return root;
}

static int find_col(int j, int x) {
    int root = x;
    while (col_next[j][root] != root) root = col_next[j][root];
    while (col_next[j][x] != x) {
        int nxt = col_next[j][x];
        col_next[j][x] = root;
        x = nxt;
    }
    return root;
}

static void remove_cell(int i, int j) {
    row_next[i][j] = find_row(i, j + 1);
    col_next[j][i] = find_col(j, i + 1);
}

static int minimum_visited_cells(void) {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            dist[i][j] = -1;
            row_next[i][j] = j;
            col_next[i][j] = j;
        }
        row_next[i][N] = N;
        col_next[i][N] = N;
    }
    static int qi[N * N], qj[N * N];
    int head = 0, tail = 0;
    remove_cell(0, 0);
    dist[0][0] = 1;
    qi[tail] = 0;
    qj[tail] = 0;
    tail++;
    while (head < tail) {
        int i = qi[head], j = qj[head];
        head++;
        if (i == N - 1 && j == N - 1) return dist[i][j];
        int reach = grid[i][j];
        int limit = j + reach < N - 1 ? j + reach : N - 1;
        int c = find_row(i, j + 1);
        while (c <= limit) {
            int next_c = find_row(i, c + 1);
            remove_cell(i, c);
            dist[i][c] = dist[i][j] + 1;
            qi[tail] = i;
            qj[tail] = c;
            tail++;
            c = next_c;
        }
        limit = i + reach < N - 1 ? i + reach : N - 1;
        int r = find_col(j, i + 1);
        while (r <= limit) {
            int next_r = find_col(j, r + 1);
            remove_cell(r, j);
            dist[r][j] = dist[i][j] + 1;
            qi[tail] = r;
            qj[tail] = j;
            tail++;
            r = next_r;
        }
    }
    return -1;
}

static int64_t seed = 2617;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t fold(int64_t check, int64_t got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    int64_t check = 0;
    for (int t = 0; t < 24; t++) {
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++)
                grid[i][j] = (int)(next_random() % 25);
        int got = minimum_visited_cells();
        check = fold(fold(fold(check, N), N), got);
    }
    printf("24 random cases: checksum %lld\n", (long long)check);
    return 0;
}

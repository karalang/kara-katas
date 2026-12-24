// LeetCode #2174 bench -- C: the star arm (breadth-first search
// over bitmask states, a clear mask per cell, distance table of
// 2^(rows * cols) entries) on 100000 random grids from the LCG:
// 1..4 rows and 1..4 columns, trimmed so rows * cols <= 15, each
// cell a one with chance one half. The grid, clear masks, distance
// table and queue are fixed stack arrays where the others
// allocate.
#include <stdio.h>

static long long remove_ones(long long rows, long long cols, long long grid[4][4]) {
    long long cells = rows * cols;
    long long start = 0;
    long long clear[15];
    for (long long r = 0; r < rows; r++) {
        for (long long c = 0; c < cols; c++) {
            if (grid[r][c] == 1) start |= 1LL << (r * cols + c);
            long long mask = 0;
            for (long long cc = 0; cc < cols; cc++) mask |= 1LL << (r * cols + cc);
            for (long long rr = 0; rr < rows; rr++) mask |= 1LL << (rr * cols + c);
            clear[r * cols + c] = mask;
        }
    }
    static long long dist[1 << 15];
    static long long queue[1 << 15];
    for (long long i = 0; i < (1LL << cells); i++) dist[i] = -1;
    long long head = 0, tail = 0;
    dist[start] = 0;
    queue[tail++] = start;
    while (head < tail) {
        long long state = queue[head++];
        if (state == 0) return dist[state];
        for (long long cell = 0; cell < cells; cell++) {
            if (state & (1LL << cell)) {
                long long next = state & ~clear[cell];
                if (dist[next] < 0) {
                    dist[next] = dist[state] + 1;
                    queue[tail++] = next;
                }
            }
        }
    }
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2174;
    long long check = 0;
    for (int i = 0; i < 100000; i++) {
        long long rows = 1 + next_random(&seed) % 4;
        long long cols = 1 + next_random(&seed) % 4;
        if (rows * cols > 15) cols = 15 / rows;
        long long grid[4][4];
        for (long long r = 0; r < rows; r++) {
            for (long long c = 0; c < cols; c++) {
                grid[r][c] = next_random(&seed) % 2;
            }
        }
        long long got = remove_ones(rows, cols, grid);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100000 random grids: checksum %lld\n", check);
    return 0;
}

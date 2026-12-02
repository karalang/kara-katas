// LeetCode #1970 bench: ten orders of the 2 * 10^4 cells of a grid of 100
// rows by 200 columns drawn once; then 500 calls of the ★ arm, each on the
// order the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>

// the root of `x`'s set, every node on the way pointed at it
static long long find(long long *parent, long long x) {
    long long root = x;
    while (parent[root] != root) root = parent[root];
    long long y = x;
    while (parent[y] != root) {
        long long next = parent[y];
        parent[y] = root;
        y = next;
    }
    return root;
}

// `cells` holds each day's 1-indexed row and column, two values a day
static long long latest_day_to_cross(long long row, long long col, const long long *cells) {
    // the days run backwards, each cell turned back to land and joined to
    // its land neighbours in a union-find, with two more nodes for the top
    // and the bottom row; the first day, counted back, on which they meet
    // is the last one a walk can cross
    long long n = row * col;
    long long top = n, bottom = n + 1;
    long long *parent = malloc((n + 2) * sizeof(long long));
    char *land = calloc(n, 1);
    for (long long i = 0; i < n + 2; i++) parent[i] = i;
    static const long long steps[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
    long long answer = 0;
    for (long long day = n - 1; day >= 0; day--) {
        long long r = cells[2 * day] - 1;
        long long c = cells[2 * day + 1] - 1;
        long long at = r * col + c;
        land[at] = 1;
        if (r == 0) {
            long long a = find(parent, at);
            parent[a] = find(parent, top);
        }
        if (r == row - 1) {
            long long a = find(parent, at);
            parent[a] = find(parent, bottom);
        }
        for (int k = 0; k < 4; k++) {
            long long nr = r + steps[k][0];
            long long nc = c + steps[k][1];
            if (nr >= 0 && nr < row && nc >= 0 && nc < col && land[nr * col + nc]) {
                long long a = find(parent, at);
                parent[a] = find(parent, nr * col + nc);
            }
        }
        if (find(parent, top) == find(parent, bottom)) {
            answer = day;
            break;
        }
    }
    free(parent);
    free(land);
    return answer;
}

static long long seed = 1970;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    enum { N = 20000 };
    long long *orders[10];
    for (int k = 0; k < 10; k++) {
        long long *cells = malloc(2 * N * sizeof(long long));
        long long m = 0;
        for (long long r = 1; r <= 100; r++) {
            for (long long c = 1; c <= 200; c++) {
                cells[2 * m] = r;
                cells[2 * m + 1] = c;
                m++;
            }
        }
        for (long long i = N - 1; i >= 1; i--) {
            long long j = next_random() % (i + 1);
            long long t0 = cells[2 * i], t1 = cells[2 * i + 1];
            cells[2 * i] = cells[2 * j];
            cells[2 * i + 1] = cells[2 * j + 1];
            cells[2 * j] = t0;
            cells[2 * j + 1] = t1;
        }
        orders[k] = cells;
    }
    long long check = 0;
    for (int r = 0; r < 500; r++) {
        long long day = latest_day_to_cross(100, 200, orders[check % 10]);
        check = (check * 31 + day) % 1000000007;
    }
    printf("500 calls: checksum %lld\n", check);
    for (int k = 0; k < 10; k++) free(orders[k]);
    return 0;
}

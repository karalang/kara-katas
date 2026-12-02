// LeetCode #2973: Find Number of Coins to Place in Tree Nodes -- the bench
// twin of coins.kara: each subtree keeps its two smallest and three
// largest costs, the nodes handled in reverse breadth-first order. Each
// node's kept list lives in one buffer, room for its own cost and five
// from each child.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 20
#define N 20000
#define ROUNDS 10

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void placed_coins(int64_t (*edges)[2], const int64_t *cost, int n, int64_t *coins) {
    int *deg = calloc(n + 1, sizeof(int));
    for (int i = 0; i < n - 1; i++) {
        deg[edges[i][0]]++;
        deg[edges[i][1]]++;
    }
    int *start = malloc((n + 1) * sizeof(int));
    start[0] = 0;
    for (int u = 0; u < n; u++) start[u + 1] = start[u] + deg[u];
    int *next = malloc(start[n] * sizeof(int));
    int *fill = calloc(n, sizeof(int));
    for (int i = 0; i < n - 1; i++) {
        int a = edges[i][0], b = edges[i][1];
        next[start[a] + fill[a]++] = b;
        next[start[b] + fill[b]++] = a;
    }
    int *order = malloc(n * sizeof(int));
    int64_t *parent = malloc(n * sizeof(int64_t));
    for (int u = 0; u < n; u++) parent[u] = -1;
    int len = 0, at = 0;
    order[len++] = 0;
    while (at < len) {
        int u = order[at++];
        for (int k = start[u]; k < start[u + 1]; k++) {
            int v = next[k];
            if (v != parent[u]) {
                parent[v] = u;
                order[len++] = v;
            }
        }
    }
    // kept lists: room for 1 + 5 * degree each
    int *kstart = malloc((n + 1) * sizeof(int));
    kstart[0] = 0;
    for (int u = 0; u < n; u++) kstart[u + 1] = kstart[u] + 1 + 5 * deg[u];
    int64_t *kbuf = malloc(kstart[n] * sizeof(int64_t));
    int *klen = malloc(n * sizeof(int));
    int64_t *size = malloc(n * sizeof(int64_t));
    for (int u = 0; u < n; u++) {
        kbuf[kstart[u]] = cost[u];
        klen[u] = 1;
        size[u] = 1;
        coins[u] = 1;
    }
    for (int k = n - 1; k >= 0; k--) {
        int u = order[k];
        int64_t *mine = kbuf + kstart[u];
        qsort(mine, klen[u], sizeof(int64_t), cmp);
        int m = klen[u];
        if (m > 5) {
            int64_t keep[5] = {mine[0], mine[1], mine[m - 3], mine[m - 2], mine[m - 1]};
            for (int i = 0; i < 5; i++) mine[i] = keep[i];
            m = klen[u] = 5;
        }
        if (size[u] >= 3) {
            int64_t top = mine[m - 1] * mine[m - 2] * mine[m - 3];
            int64_t low = mine[0] * mine[1] * mine[m - 1];
            int64_t best = top > low ? top : low;
            coins[u] = best > 0 ? best : 0;
        }
        int64_t p = parent[u];
        if (p >= 0) {
            size[p] += size[u];
            for (int i = 0; i < m; i++) kbuf[kstart[p] + klen[p]++] = mine[i];
        }
    }
    free(deg); free(start); free(next); free(fill); free(order); free(parent);
    free(kstart); free(kbuf); free(klen); free(size);
}

static int64_t seed = 2973;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t edges[COUNT][N - 1][2];
static int64_t costs[COUNT][N];
static int64_t coins[N];

static int64_t fold(const int64_t *c, int n) {
    int64_t check = 0;
    for (int i = 0; i < n; i++) check = (check * 31 + c[i] % 1000000007 + 1000000007) % 1000000007;
    return check;
}

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int64_t v = 1; v < N; v++) {
            int64_t u = next_random() % v;
            if (next_random() % 2 == 0) {
                edges[c][v - 1][0] = u;
                edges[c][v - 1][1] = v;
            } else {
                edges[c][v - 1][0] = v;
                edges[c][v - 1][1] = u;
            }
        }
        for (int64_t i = N - 2; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t a = edges[c][i][0], b = edges[c][i][1];
            edges[c][i][0] = edges[c][j][0];
            edges[c][i][1] = edges[c][j][1];
            edges[c][j][0] = a;
            edges[c][j][1] = b;
        }
        for (int i = 0; i < N; i++) costs[c][i] = next_random() % 20001 - 10000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            placed_coins(edges[c], costs[c], N, coins);
            check = (check * 31 + fold(coins, N) + round) % 1000000007;
        }
    printf("%d trees of %d nodes, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

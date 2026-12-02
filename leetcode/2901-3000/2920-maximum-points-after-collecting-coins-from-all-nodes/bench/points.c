// LeetCode #2920: Maximum Points After Collecting Coins From All Nodes
// -- the bench's C mirror (see points.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define LEVELS 15

static int64_t seed = 2920;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// edges as two arrays of ends; the adjacency in compressed rows
static int64_t maximum_points(const int64_t *ea, const int64_t *eb, int64_t n, const int64_t *coins, int64_t k) {
    int64_t *deg = calloc((size_t)n + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n - 1; i++) {
        deg[ea[i] + 1]++;
        deg[eb[i] + 1]++;
    }
    for (int64_t v = 0; v < n; v++) deg[v + 1] += deg[v];
    int64_t *fill = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t v = 0; v < n; v++) fill[v] = deg[v];
    int64_t *adj = malloc(sizeof(int64_t) * (size_t)(2 * (n - 1) + 1));
    for (int64_t i = 0; i < n - 1; i++) {
        adj[fill[ea[i]]++] = eb[i];
        adj[fill[eb[i]]++] = ea[i];
    }
    int64_t *parent = malloc(sizeof(int64_t) * (size_t)n);
    int64_t *order = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t v = 0; v < n; v++) parent[v] = -1;
    int64_t len = 1;
    order[0] = 0;
    for (int64_t i = 0; i < len; i++) {
        int64_t v = order[i];
        for (int64_t e = deg[v]; e < deg[v + 1]; e++) {
            int64_t u = adj[e];
            if (u != parent[v]) {
                parent[u] = v;
                order[len++] = u;
            }
        }
    }
    int64_t *best = calloc((size_t)n * LEVELS, sizeof(int64_t));
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t v = order[i];
        for (int64_t j = 0; j < LEVELS; j++) {
            int64_t next = j + 1 < LEVELS - 1 ? j + 1 : LEVELS - 1;
            int64_t take = (coins[v] >> j) - k;
            int64_t halve = coins[v] >> (j + 1);
            for (int64_t e = deg[v]; e < deg[v + 1]; e++) {
                int64_t u = adj[e];
                if (u != parent[v]) {
                    take += best[u * LEVELS + j];
                    halve += best[u * LEVELS + next];
                }
            }
            best[v * LEVELS + j] = take > halve ? take : halve;
        }
    }
    int64_t answer = best[0];
    free(deg);
    free(fill);
    free(adj);
    free(parent);
    free(order);
    free(best);
    return answer;
}

int main(void) {
    enum { COUNT = 6, ROUNDS = 2, N = 100000 };
    const int64_t reaches[3] = {1, 3, 100000};
    int64_t *ea = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *eb = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *coins = malloc(sizeof(int64_t) * COUNT * N);
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int64_t i = 1; i < N; i++) {
            int64_t reach = i < reaches[c % 3] ? i : reaches[c % 3];
            ea[(int64_t)c * N + i - 1] = i - 1 - next_random() % reach;
            eb[(int64_t)c * N + i - 1] = i;
        }
        for (int64_t i = 0; i < N; i++) coins[(int64_t)c * N + i] = next_random() % 10001;
        ks[c] = next_random() % 10001;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 +
                     maximum_points(ea + (int64_t)c * N, eb + (int64_t)c * N, N, coins + (int64_t)c * N, ks[c]) +
                     round) %
                    1000000007;
    printf("%d trees of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(ea);
    free(eb);
    free(coins);
    return 0;
}

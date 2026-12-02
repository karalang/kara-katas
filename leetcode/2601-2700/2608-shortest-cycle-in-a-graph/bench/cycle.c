// LeetCode #2608: Shortest Cycle in a Graph -- the ★ arm in C, benched:
// the same breadth-first search from every vertex (adjacency in arrays,
// the queue a ring of n), and the same workload as cycle.kara.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find_shortest_cycle(int64_t n, const int64_t *eu, const int64_t *ev, int64_t m) {
    int64_t *deg = calloc(n + 1, sizeof(int64_t));
    for (int64_t e = 0; e < m; e++) {
        deg[eu[e] + 1]++;
        deg[ev[e] + 1]++;
    }
    for (int64_t i = 0; i < n; i++) deg[i + 1] += deg[i];
    int64_t *adj = malloc(2 * m * sizeof(int64_t));
    int64_t *fill = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) fill[i] = deg[i];
    for (int64_t e = 0; e < m; e++) {
        adj[fill[eu[e]]++] = ev[e];
        adj[fill[ev[e]]++] = eu[e];
    }
    int64_t *dist = malloc(n * sizeof(int64_t));
    int64_t *parent = malloc(n * sizeof(int64_t));
    int64_t *queue = malloc(n * sizeof(int64_t));
    int64_t best = n + 1;
    for (int64_t start = 0; start < n; start++) {
        for (int64_t i = 0; i < n; i++) { dist[i] = -1; parent[i] = -1; }
        int64_t head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int64_t u = queue[head++];
            for (int64_t j = deg[u]; j < deg[u + 1]; j++) {
                int64_t v = adj[j];
                if (dist[v] < 0) {
                    dist[v] = dist[u] + 1;
                    parent[v] = u;
                    queue[tail++] = v;
                } else if (v != parent[u]) {
                    int64_t c = dist[u] + dist[v] + 1;
                    if (c < best) best = c;
                }
            }
        }
    }
    free(deg); free(adj); free(fill); free(dist); free(parent); free(queue);
    return best > n ? -1 : best;
}

static int64_t seed = 2608;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void fresh_edge(int64_t n, bool *has, int64_t *u_out, int64_t *v_out) {
    for (;;) {
        int64_t u = next_random() % n;
        int64_t v = next_random() % n;
        if (u != v && !has[u * n + v]) {
            has[u * n + v] = true;
            has[v * n + u] = true;
            *u_out = u;
            *v_out = v;
            return;
        }
    }
}

int main(void) {
    int64_t n = 1000, m = 1000;
    bool *has = calloc(n * n, sizeof(bool));
    int64_t eu[1000], ev[1000];
    for (int64_t e = 0; e < m; e++) fresh_edge(n, has, &eu[e], &ev[e]);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int r = 0; r < 5; r++) {
            int64_t i = next_random() % 1000;
            has[eu[i] * n + ev[i]] = false;
            has[ev[i] * n + eu[i]] = false;
            fresh_edge(n, has, &eu[i], &ev[i]);
        }
        check = (check * 31 + find_shortest_cycle(n, eu, ev, m) + 1 + pass) % 1000000007;
    }
    printf("20 passes over 1000 vertices and 1000 edges: checksum %lld\n", (long long)check);
    free(has);
    return 0;
}

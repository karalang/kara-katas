// LeetCode #3372 -- the bench in C, the ★ arm: a breadth-first walk from
// every node of each tree counts the nodes within reach; a node of the
// first tree, joined by one new edge to the best node of the second, gains
// that node's count within k - 1, the same for every node of the first
// tree. Each tree's neighbours kept as slices of one block, sized by
// counting first; each walk mallocs and frees its own distances and queue.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 1000
#define ROUNDS 20

typedef struct {
    int64_t n;
    int64_t *start; /* n + 1 offsets */
    int64_t *adj;   /* 2 (n - 1) neighbours */
} Tree;

static Tree adjacency(const int64_t (*edges)[2], int64_t m) {
    Tree t;
    t.n = m + 1;
    t.start = calloc(t.n + 1, sizeof(int64_t));
    t.adj = malloc(2 * m * sizeof(int64_t));
    for (int64_t i = 0; i < m; i++) {
        t.start[edges[i][0] + 1]++;
        t.start[edges[i][1] + 1]++;
    }
    for (int64_t i = 0; i < t.n; i++) t.start[i + 1] += t.start[i];
    int64_t *fill = malloc(t.n * sizeof(int64_t));
    for (int64_t i = 0; i < t.n; i++) fill[i] = t.start[i];
    for (int64_t i = 0; i < m; i++) {
        int64_t u = edges[i][0], v = edges[i][1];
        t.adj[fill[u]++] = v;
        t.adj[fill[v]++] = u;
    }
    free(fill);
    return t;
}

static void release(Tree t) {
    free(t.start);
    free(t.adj);
}

static int64_t within(const Tree *t, int64_t start, int64_t reach) {
    if (reach < 0) return 0;
    int64_t *dist = malloc(t->n * sizeof(int64_t));
    for (int64_t i = 0; i < t->n; i++) dist[i] = -1;
    int64_t *queue = malloc(t->n * sizeof(int64_t));
    int64_t len = 0, head = 0;
    dist[start] = 0;
    queue[len++] = start;
    while (head < len) {
        int64_t u = queue[head++];
        if (dist[u] == reach) continue;
        for (int64_t j = t->start[u]; j < t->start[u + 1]; j++) {
            int64_t v = t->adj[j];
            if (dist[v] < 0) {
                dist[v] = dist[u] + 1;
                queue[len++] = v;
            }
        }
    }
    free(dist);
    free(queue);
    return len;
}

static void max_target_nodes(const int64_t (*e1)[2], const int64_t (*e2)[2], int64_t m, int64_t k,
                             int64_t *out) {
    Tree first = adjacency(e1, m);
    Tree second = adjacency(e2, m);
    int64_t best = 0;
    for (int64_t v = 0; v < second.n; v++) {
        int64_t c = within(&second, v, k - 1);
        if (v == 0 || c > best) best = c;
    }
    for (int64_t u = 0; u < first.n; u++) out[u] = within(&first, u, k) + best;
    release(first);
    release(second);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // two random trees of 1000 nodes, the constraints' most, drawn once;
    // then 20 rounds, the r-th answering with k = 2 + r
    static int64_t edges1[N - 1][2], edges2[N - 1][2], out[N];
    int64_t seed = 3372;
    for (int64_t i = 1; i < N; i++) {
        edges1[i - 1][0] = next_random(&seed) % i;
        edges1[i - 1][1] = i;
    }
    for (int64_t i = 1; i < N; i++) {
        edges2[i - 1][0] = next_random(&seed) % i;
        edges2[i - 1][1] = i;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        max_target_nodes((const int64_t (*)[2])edges1, (const int64_t (*)[2])edges2, N - 1, 2 + r, out);
        for (int64_t u = 0; u < N; u++) {
            total += out[u];
            check = (check * 31 + out[u]) % 1000000007;
        }
    }
    printf("20 rounds over 1000 and 1000 nodes: sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}

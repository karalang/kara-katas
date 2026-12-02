// LeetCode #3004: Maximum Subtree of the Same Color -- the bench twin of
// subtree.kara: an explicit stack orders every node before its
// children, and the order walked back settles each node's size and
// whether its subtree is one color.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3004;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t maximum_subtree_size(const int64_t *edges, int64_t n, const int64_t *colors) {
    // adjacency as compressed rows: degree counts, then offsets
    int64_t *start = calloc(n + 1, sizeof *start);
    int64_t *adj = malloc(sizeof *adj * (2 * n));
    int64_t *fill = malloc(sizeof *fill * n);
    for (int64_t e = 0; e < n - 1; e++) {
        start[edges[2 * e] + 1]++;
        start[edges[2 * e + 1] + 1]++;
    }
    for (int64_t v = 0; v < n; v++) {
        start[v + 1] += start[v];
        fill[v] = start[v];
    }
    for (int64_t e = 0; e < n - 1; e++) {
        int64_t a = edges[2 * e], b = edges[2 * e + 1];
        adj[fill[a]++] = b;
        adj[fill[b]++] = a;
    }
    int64_t *parent = malloc(sizeof *parent * n);
    int64_t *order = malloc(sizeof *order * n);
    int64_t *stack = malloc(sizeof *stack * n);
    char *seen = calloc(n, 1);
    int64_t *size = malloc(sizeof *size * n);
    char *uniform = malloc(n);
    for (int64_t v = 0; v < n; v++) {
        parent[v] = -1;
        size[v] = 1;
        uniform[v] = 1;
    }
    int64_t top = 0, count = 0;
    stack[top++] = 0;
    seen[0] = 1;
    while (top > 0) {
        int64_t v = stack[--top];
        order[count++] = v;
        for (int64_t i = start[v]; i < start[v + 1]; i++) {
            int64_t u = adj[i];
            if (!seen[u]) {
                seen[u] = 1;
                parent[u] = v;
                stack[top++] = u;
            }
        }
    }
    int64_t best = 0;
    for (int64_t i = count - 1; i >= 0; i--) {
        int64_t v = order[i];
        if (uniform[v] && size[v] > best) {
            best = size[v];
        }
        int64_t p = parent[v];
        if (p >= 0) {
            size[p] += size[v];
            if (!uniform[v] || colors[v] != colors[p]) {
                uniform[p] = 0;
            }
        }
    }
    free(start);
    free(adj);
    free(fill);
    free(parent);
    free(order);
    free(stack);
    free(seen);
    free(size);
    free(uniform);
    return best;
}

int main(void) {
    const int64_t count = 20, n = 50000, rounds = 10;
    int64_t *edges = malloc(sizeof *edges * count * 2 * (n - 1));
    int64_t *colors = malloc(sizeof *colors * count * n);
    for (int64_t t = 0; t < count; t++) {
        int64_t *e = edges + t * 2 * (n - 1);
        for (int64_t i = 1; i < n; i++) {
            e[2 * (i - 1)] = next_random() % i;
            e[2 * (i - 1) + 1] = i;
        }
        for (int64_t i = n - 2; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t a = e[2 * i], b = e[2 * i + 1];
            e[2 * i] = e[2 * j];
            e[2 * i + 1] = e[2 * j + 1];
            e[2 * j] = a;
            e[2 * j + 1] = b;
        }
        int64_t palette = 1 + next_random() % 3;
        for (int64_t v = 0; v < n; v++) {
            colors[t * n + v] = 1 + next_random() % palette;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t t = 0; t < count; t++) {
            check = (check * 31 + maximum_subtree_size(edges + t * 2 * (n - 1), n, colors + t * n) + round) % 1000000007;
        }
    }
    printf("%lld trees of %lld nodes, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(edges);
    free(colors);
    return 0;
}

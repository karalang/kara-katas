// LeetCode #3367 -- the bench in C, the ★ arm: the tree rooted at 0 and
// walked in an order from a stack; then in reverse, each node's two bests
// from its children's gains, sorted, the largest above 0 taken. The
// neighbours are kept as offsets into one block, and each node's gains in
// a slice of another, sized by its count of children.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000
#define ROUNDS 10

static int descending(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x < y) - (x > y);
}

static int64_t maximize_sum_of_weights(int64_t edges[][3], int64_t m, int64_t k) {
    int64_t n = m + 1;
    int64_t *start = calloc(n + 1, sizeof(int64_t));
    for (int64_t e = 0; e < m; e++) {
        start[edges[e][0] + 1]++;
        start[edges[e][1] + 1]++;
    }
    for (int64_t u = 0; u < n; u++) start[u + 1] += start[u];
    int64_t *fill = malloc(n * sizeof(int64_t));
    memcpy(fill, start, n * sizeof(int64_t));
    int64_t *to = malloc(2 * m * sizeof(int64_t)), *weight = malloc(2 * m * sizeof(int64_t));
    for (int64_t e = 0; e < m; e++) {
        int64_t u = edges[e][0], v = edges[e][1], w = edges[e][2];
        to[fill[u]] = v;
        weight[fill[u]++] = w;
        to[fill[v]] = u;
        weight[fill[v]++] = w;
    }
    int64_t *parent = malloc(n * sizeof(int64_t)), *up = calloc(n, sizeof(int64_t));
    char *seen = calloc(n, 1);
    int64_t *order = malloc(n * sizeof(int64_t)), *stack = malloc(n * sizeof(int64_t));
    for (int64_t u = 0; u < n; u++) parent[u] = -1;
    int64_t count = 0, top = 0;
    seen[0] = 1;
    stack[top++] = 0;
    while (top > 0) {
        int64_t u = stack[--top];
        order[count++] = u;
        for (int64_t i = start[u]; i < start[u + 1]; i++) {
            int64_t v = to[i];
            if (!seen[v]) {
                seen[v] = 1;
                parent[v] = u;
                up[v] = weight[i];
                stack[top++] = v;
            }
        }
    }
    int64_t *gain_start = calloc(n + 1, sizeof(int64_t));
    for (int64_t u = 1; u < n; u++) gain_start[parent[u] + 1]++;
    for (int64_t u = 0; u < n; u++) gain_start[u + 1] += gain_start[u];
    int64_t *gain_count = calloc(n, sizeof(int64_t));
    int64_t *gains = malloc((n > 1 ? n - 1 : 1) * sizeof(int64_t));
    int64_t *free_best = calloc(n, sizeof(int64_t)), *held = calloc(n, sizeof(int64_t)), *base = calloc(n, sizeof(int64_t));
    for (int64_t c = n - 1; c >= 0; c--) {
        int64_t u = order[c];
        int64_t *g = gains + gain_start[u];
        int64_t len = gain_count[u];
        qsort(g, len, sizeof(int64_t), descending);
        int64_t f = base[u], h = base[u];
        for (int64_t i = 0; i < len && i < k; i++)
            if (g[i] > 0) f += g[i];
        for (int64_t i = 0; i < len && i < k - 1; i++)
            if (g[i] > 0) h += g[i];
        free_best[u] = f;
        held[u] = h;
        int64_t p = parent[u];
        if (p >= 0) {
            base[p] += f;
            gains[gain_start[p] + gain_count[p]++] = up[u] + h - f;
        }
    }
    int64_t out = free_best[0];
    free(start); free(fill); free(to); free(weight); free(parent); free(up); free(seen);
    free(order); free(stack); free(gain_start); free(gain_count); free(gains);
    free(free_best); free(held); free(base);
    return out;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // a random tree of 10^5 nodes, the constraints' most, weights up to
    // 10^6, drawn once; then 10 rounds, the r-th setting one edge's
    // weight and answering with k = 1 + r % 5
    int64_t seed = 3367;
    static int64_t edges[N - 1][3];
    for (int64_t i = 1; i < N; i++) {
        int64_t p = next_random(&seed) % i;
        int64_t hi = next_random(&seed);
        int64_t lo = next_random(&seed);
        edges[i - 1][0] = p;
        edges[i - 1][1] = i;
        edges[i - 1][2] = 1 + (hi * 32768 + lo) % 1000000;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        edges[r * 7919 % (N - 1)][2] = 1 + r * 104729 % 1000000;
        int64_t got = maximize_sum_of_weights(edges, N - 1, 1 + r % 5);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d rounds over %d nodes: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}

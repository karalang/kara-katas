// LeetCode #2581: Count Number of Possible Root Nodes -- the ★ arm in C,
// benched: the same rerooting and the same workload as roots.kara. C has
// no set, so the guesses go in an open-addressed hash table keyed by
// u * 65536 + v + 1, and the adjacency lists are packed by offset.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define NODES 50000
#define TREES 4

typedef struct { int64_t a, b; } pair;

static uint64_t *table;
static size_t mask;

static uint64_t slot_of(uint64_t key) { return (key * 0x9E3779B97F4A7C15ull) >> 20; }

static void put(int64_t u, int64_t v) {
    uint64_t key = (uint64_t)(u * 65536 + v + 1);
    size_t s = slot_of(key) & mask;
    while (table[s] != 0 && table[s] != key) s = (s + 1) & mask;
    table[s] = key;
}

static int has(int64_t u, int64_t v) {
    uint64_t key = (uint64_t)(u * 65536 + v + 1);
    size_t s = slot_of(key) & mask;
    while (table[s] != 0) {
        if (table[s] == key) return 1;
        s = (s + 1) & mask;
    }
    return 0;
}

static int64_t root_count(const pair *edges, int64_t m, const pair *guesses, int64_t g, int64_t k) {
    int64_t n = m + 1;
    int64_t *start = calloc(n + 1, sizeof *start);
    int64_t *adj = malloc(2 * m * sizeof *adj);
    for (int64_t i = 0; i < m; i++) {
        start[edges[i].a + 1]++;
        start[edges[i].b + 1]++;
    }
    for (int64_t i = 0; i < n; i++) start[i + 1] += start[i];
    int64_t *fill = malloc(n * sizeof *fill);
    for (int64_t i = 0; i < n; i++) fill[i] = start[i];
    for (int64_t i = 0; i < m; i++) {
        adj[fill[edges[i].a]++] = edges[i].b;
        adj[fill[edges[i].b]++] = edges[i].a;
    }
    size_t size = 1;
    while (size < (size_t)(2 * g + 2)) size <<= 1;
    table = calloc(size, sizeof *table);
    mask = size - 1;
    for (int64_t i = 0; i < g; i++) put(guesses[i].a, guesses[i].b);
    int64_t *parent = malloc(n * sizeof *parent);
    for (int64_t i = 0; i < n; i++) parent[i] = -1;
    int64_t *order = malloc(n * sizeof *order);
    int64_t len = 1;
    order[0] = 0;
    for (int64_t i = 0; i < len; i++) {
        int64_t u = order[i];
        for (int64_t j = start[u]; j < start[u + 1]; j++) {
            int64_t v = adj[j];
            if (v != parent[u]) {
                parent[v] = u;
                order[len++] = v;
            }
        }
    }
    int64_t *right = calloc(n, sizeof *right);
    for (int64_t i = 1; i < len; i++) {
        int64_t v = order[i];
        if (has(parent[v], v)) right[0]++;
    }
    int64_t roots = 0;
    for (int64_t i = 0; i < len; i++) {
        int64_t u = order[i];
        if (u != 0) {
            int64_t p = parent[u];
            right[u] = right[p];
            if (has(p, u)) right[u]--;
            if (has(u, p)) right[u]++;
        }
        if (right[u] >= k) roots++;
    }
    free(start); free(adj); free(fill); free(table); free(parent); free(order); free(right);
    return roots;
}

static int64_t seed = 2581;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    static pair trees[TREES][NODES - 1];
    static int64_t picks[TREES][NODES - 1];
    static pair guesses[2 * (NODES - 1)];
    for (int t = 0; t < TREES; t++) {
        for (int64_t v = 1; v < NODES; v++) {
            trees[t][v - 1] = (pair){wide() % v, v};
            picks[t][v - 1] = next_random() % 4;
        }
    }
    int64_t count = TREES, check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int t = 0; t < TREES; t++) {
            int64_t at = wide() % 49999;
            picks[t][at] = next_random() % 4;
        }
        int64_t first = check % count;
        for (int64_t i = 0; i < count; i++) {
            int64_t t = (first + i) % count;
            int64_t g = 0, down = 0;
            for (int64_t e = 0; e < NODES - 1; e++) {
                pair edge = trees[t][e];
                int64_t p = picks[t][e];
                if (p == 1 || p == 3) {
                    guesses[g++] = edge;
                    down++;
                }
                if (p == 2 || p == 3) guesses[g++] = (pair){edge.b, edge.a};
            }
            int64_t k = down + next_random() % 21 - 10;
            check = (check * 31 + root_count(trees[t], NODES - 1, guesses, g, k) + pass) % 1000000007;
        }
    }
    printf("10 passes over 4 trees of 50000 nodes: checksum %lld\n", (long long)check);
    return 0;
}

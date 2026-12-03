// LeetCode #3249 -- the tree is walked from node 0 in breadth-first
// order, keeping each node's parent; read back to front, that order
// has every child before its parent, so subtree sizes add up in one
// pass. A node is good when all its children's subtrees have the same
// size: each node keeps the size of its first child seen, and a child
// of another size marks the parent bad. O(n)
// The adjacency lists are packed in one array, as C has no vector.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define TREES 12
#define NODES 100000

static int64_t seed = 3249;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t count_good_nodes(const int64_t (*edges)[2], int64_t m) {
    int64_t n = m + 1;
    int64_t *start = calloc(n + 1, sizeof(int64_t));
    int64_t *adjacent = malloc(sizeof(int64_t) * 2 * m);
    for (int64_t k = 0; k < m; k++) {
        start[edges[k][0] + 1]++;
        start[edges[k][1] + 1]++;
    }
    for (int64_t u = 0; u < n; u++) start[u + 1] += start[u];
    int64_t *fill = malloc(sizeof(int64_t) * n);
    for (int64_t u = 0; u < n; u++) fill[u] = start[u];
    for (int64_t k = 0; k < m; k++) {
        adjacent[fill[edges[k][0]]++] = edges[k][1];
        adjacent[fill[edges[k][1]]++] = edges[k][0];
    }
    int64_t *parent = malloc(sizeof(int64_t) * n);
    for (int64_t u = 0; u < n; u++) parent[u] = -1;
    int64_t *order = malloc(sizeof(int64_t) * n);
    int64_t len = 0, head = 0;
    order[len++] = 0;
    while (head < len) {
        int64_t u = order[head++];
        for (int64_t k = start[u]; k < start[u + 1]; k++) {
            int64_t v = adjacent[k];
            if (v != parent[u]) {
                parent[v] = u;
                order[len++] = v;
            }
        }
    }
    int64_t *size = malloc(sizeof(int64_t) * n);
    // the size of each node's first child seen, 0 for none yet
    int64_t *first = calloc(n, sizeof(int64_t));
    bool *good = malloc(sizeof(bool) * n);
    for (int64_t u = 0; u < n; u++) {
        size[u] = 1;
        good[u] = true;
    }
    for (int64_t k = len - 1; k >= 0; k--) {
        int64_t u = order[k], p = parent[u];
        if (p >= 0) {
            size[p] += size[u];
            if (first[p] == 0) first[p] = size[u];
            else if (first[p] != size[u]) good[p] = false;
        }
    }
    int64_t count = 0;
    for (int64_t u = 0; u < n; u++) count += good[u];
    free(start);
    free(adjacent);
    free(fill);
    free(parent);
    free(order);
    free(size);
    free(first);
    free(good);
    return count;
}

static int64_t (*random_tree(int64_t n))[2] {
    // each node from 1 on hangs from a random earlier one; each edge
    // written either way round, and the edges shuffled
    int64_t (*edges)[2] = malloc(sizeof(int64_t[2]) * (n - 1));
    for (int64_t i = 1; i < n; i++) {
        int64_t p = next_random() % i;
        if (next_random() % 2 == 0) {
            edges[i - 1][0] = p;
            edges[i - 1][1] = i;
        } else {
            edges[i - 1][0] = i;
            edges[i - 1][1] = p;
        }
    }
    for (int64_t i = n - 2; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t a = edges[i][0], b = edges[i][1];
        edges[i][0] = edges[j][0];
        edges[i][1] = edges[j][1];
        edges[j][0] = a;
        edges[j][1] = b;
    }
    return edges;
}

int main(void) {
    // 12 random trees of 100000 nodes, the constraints' most, each node
    // hung from a random earlier one, all drawn before any is counted
    int64_t (*trees[TREES])[2];
    for (int t = 0; t < TREES; t++) trees[t] = random_tree(NODES);
    int64_t total = 0, check = 0;
    for (int t = 0; t < TREES; t++) {
        int64_t good = count_good_nodes((const int64_t(*)[2])trees[t], NODES - 1);
        total += good;
        check = (check * 31 + good) % 1000000007;
        free(trees[t]);
    }
    printf("12 random trees of 100000 nodes: good sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

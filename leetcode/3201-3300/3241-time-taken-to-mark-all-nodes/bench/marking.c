// LeetCode #3241 -- a node is marked 1 after an odd neighbour reaches
// it, 2 after an even one, so the time to mark everything from a start
// is its longest path out, each node on it weighing 1 if odd and 2 if
// even, the start itself free. Rerooting: a sweep up the tree keeps
// each node's two best paths down through different children, and a
// sweep down hands every child the best path that leaves through its
// parent. O(n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define NODES 100000

static int64_t weight(int64_t v) { return v % 2 == 1 ? 1 : 2; }

/* times[v] for every node of the tree given by its n - 1 edges */
static void time_taken(int64_t n, const int64_t (*edges)[2], int64_t *times) {
    /* adjacency in compressed rows */
    int64_t *degree = calloc(n + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n - 1; i++) {
        degree[edges[i][0] + 1]++;
        degree[edges[i][1] + 1]++;
    }
    for (int64_t v = 0; v < n; v++) {
        degree[v + 1] += degree[v];
    }
    int64_t *fill = malloc(sizeof(int64_t) * n);
    int64_t *next_to = malloc(sizeof(int64_t) * 2 * (n - 1));
    for (int64_t v = 0; v < n; v++) {
        fill[v] = degree[v];
    }
    for (int64_t i = 0; i < n - 1; i++) {
        next_to[fill[edges[i][0]]++] = edges[i][1];
        next_to[fill[edges[i][1]]++] = edges[i][0];
    }
    /* a breadth-first order from node 0, parents before children */
    int64_t *parent = malloc(sizeof(int64_t) * n);
    int64_t *order = malloc(sizeof(int64_t) * n);
    for (int64_t v = 0; v < n; v++) {
        parent[v] = -1;
    }
    int64_t length = 1, head = 0;
    order[0] = 0;
    while (head < length) {
        int64_t u = order[head++];
        for (int64_t k = degree[u]; k < degree[u + 1]; k++) {
            int64_t v = next_to[k];
            if (v != parent[u]) {
                parent[v] = u;
                order[length++] = v;
            }
        }
    }
    /* the best and second best paths down, and the child the best runs
       through */
    int64_t *best = calloc(n, sizeof(int64_t));
    int64_t *second = calloc(n, sizeof(int64_t));
    int64_t *through = malloc(sizeof(int64_t) * n);
    for (int64_t v = 0; v < n; v++) {
        through[v] = -1;
    }
    for (int64_t k = n - 1; k >= 1; k--) {
        int64_t v = order[k], p = parent[v];
        int64_t path = weight(v) + best[v];
        if (path > best[p]) {
            second[p] = best[p];
            best[p] = path;
            through[p] = v;
        } else if (path > second[p]) {
            second[p] = path;
        }
    }
    /* the best path leaving each node through its parent */
    int64_t *up = calloc(n, sizeof(int64_t));
    for (int64_t k = 1; k < n; k++) {
        int64_t v = order[k], p = parent[v];
        int64_t sideways = through[p] == v ? second[p] : best[p];
        int64_t outside = up[p] > sideways ? up[p] : sideways;
        up[v] = weight(p) + outside;
    }
    for (int64_t v = 0; v < n; v++) {
        times[v] = best[v] > up[v] ? best[v] : up[v];
    }
    free(degree);
    free(fill);
    free(next_to);
    free(parent);
    free(order);
    free(best);
    free(second);
    free(through);
    free(up);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 16 random trees of 100000 nodes, the constraints' most, each node
       joined to one of the 1 to 1000 nodes before it; all drawn before
       any is answered */
    int64_t seed = 3241;
    static int64_t trees[16][NODES - 1][2];
    for (int t = 0; t < 16; t++) {
        int64_t reach = 1 + next_random(&seed) % 1000;
        for (int64_t v = 1; v < NODES; v++) {
            int64_t span = v < reach ? v : reach;
            trees[t][v - 1][0] = v;
            trees[t][v - 1][1] = v - 1 - next_random(&seed) % span;
        }
    }
    static int64_t times[NODES];
    int64_t total = 0, check = 0;
    for (int t = 0; t < 16; t++) {
        time_taken(NODES, (const int64_t (*)[2])trees[t], times);
        int64_t largest = 0, folded = 0;
        for (int64_t v = 0; v < NODES; v++) {
            largest = times[v] > largest ? times[v] : largest;
            folded = (folded * 31 + times[v]) % 1000000007;
        }
        total += largest;
        check = (check * 31 + folded) % 1000000007;
    }
    printf("16 trees of 100000 nodes: largest-time sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

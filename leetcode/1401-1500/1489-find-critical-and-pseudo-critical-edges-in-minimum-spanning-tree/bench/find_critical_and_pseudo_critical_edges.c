// LeetCode #1489: Find Critical and Pseudo-Critical Edges in Minimum
// Spanning Tree -- the bench in C, mirroring the ★ arm: Kruskal's weight
// once, then once for each edge left out and once for each edge taken first.
// The pairs already joined are kept in a bit matrix, since C has no set.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100
#define M 200

static int ea[M], eb[M], ew[M];
static int parent[N], parts;

static int find(int x) {
    int root = x;
    while (parent[root] != root) root = parent[root];
    while (parent[x] != root) {
        int up = parent[x];
        parent[x] = root;
        x = up;
    }
    return root;
}

static int join(int a, int b) {
    int ra = find(a), rb = find(b);
    if (ra == rb) return 0;
    parent[ra] = rb;
    parts--;
    return 1;
}

// -1 when no tree spans
static int64_t tree_weight(int n, int m, const int *order, int skip, int force) {
    for (int i = 0; i < n; i++) parent[i] = i;
    parts = n;
    int64_t total = 0;
    if (force >= 0) {
        join(ea[force], eb[force]);
        total += ew[force];
    }
    for (int k = 0; k < m; k++) {
        int i = order[k];
        if (i != skip && join(ea[i], eb[i])) total += ew[i];
    }
    return parts == 1 ? total : -1;
}

static int by_weight(const void *x, const void *y) {
    int a = *(const int *)x, b = *(const int *)y;
    if (ew[a] != ew[b]) return ew[a] < ew[b] ? -1 : 1;
    return a < b ? -1 : a > b;
}

static int critical[M], pseudo[M], ncrit, npseudo;

static void find_critical_and_pseudo_critical_edges(int n, int m) {
    int order[M];
    for (int i = 0; i < m; i++) order[i] = i;
    qsort(order, m, sizeof(int), by_weight);
    int64_t best = tree_weight(n, m, order, -1, -1);
    ncrit = npseudo = 0;
    for (int i = 0; i < m; i++) {
        if (tree_weight(n, m, order, i, -1) != best) critical[ncrit++] = i;
        else if (tree_weight(n, m, order, -1, i) == best) pseudo[npseudo++] = i;
    }
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1489;
    static unsigned char joined[N][N];
    int m = 0;
    for (int64_t v = 1; v < N; v++) {
        int64_t u = next_random(&seed) % v;
        joined[u][v] = 1;
        ea[m] = (int)u; eb[m] = (int)v; ew[m] = (int)(1 + next_random(&seed) % 50); m++;
    }
    while (m < M) {
        int64_t a = next_random(&seed) % N, b = next_random(&seed) % N;
        int64_t lo = a < b ? a : b, hi = a < b ? b : a;
        if (a != b && !joined[lo][hi]) {
            joined[lo][hi] = 1;
            ea[m] = (int)lo; eb[m] = (int)hi; ew[m] = (int)(1 + next_random(&seed) % 50); m++;
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 2000; pass++) {
        ew[(check + pass * 37) % M] = (int)(1 + (check + pass) % 50);
        find_critical_and_pseudo_critical_edges(N, m);
        check = (check * 31 + ncrit + 1) % 1000000007;
        for (int i = 0; i < ncrit; i++) check = (check * 31 + critical[i] + 1) % 1000000007;
        check = (check * 31 + npseudo + 1) % 1000000007;
        for (int i = 0; i < npseudo; i++) check = (check * 31 + pseudo[i] + 1) % 1000000007;
    }
    printf("2000 passes over 200 edges: checksum %lld\n", (long long)check);
    return 0;
}

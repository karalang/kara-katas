// LeetCode #1971 bench: five graphs of 2 * 10^5 nodes and 2 * 10^5
// random edges drawn once; then 60 calls of the ★ arm, each on the graph,
// source and destination the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>

// the root of `x`'s set, every node on the way pointed at it
static long long find(long long *parent, long long x) {
    long long root = x;
    while (parent[root] != root) root = parent[root];
    long long y = x;
    while (parent[y] != root) {
        long long next = parent[y];
        parent[y] = root;
        y = next;
    }
    return root;
}

// `edges` holds `m` pairs, two values each
static int valid_path(long long n, const long long *edges, long long m, long long source, long long destination) {
    // every edge joins its ends' sets in a union-find; a path exists when
    // the source and the destination end in one set
    long long *parent = malloc(n * sizeof(long long));
    for (long long i = 0; i < n; i++) parent[i] = i;
    for (long long k = 0; k < m; k++) {
        long long a = find(parent, edges[2 * k]);
        long long b = find(parent, edges[2 * k + 1]);
        parent[a] = b;
    }
    int ok = find(parent, source) == find(parent, destination);
    free(parent);
    return ok;
}

static long long seed = 1971;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const long long n = 200000, m = 200000;
    long long *graphs[5];
    for (int g = 0; g < 5; g++) {
        long long *edges = malloc(2 * m * sizeof(long long));
        long long k = 0;
        while (k < m) {
            long long a = (next_random() * 32768 + next_random()) % n;
            long long b = (next_random() * 32768 + next_random()) % n;
            if (a != b) {
                edges[2 * k] = a;
                edges[2 * k + 1] = b;
                k++;
            }
        }
        graphs[g] = edges;
    }
    long long check = 0;
    for (int r = 0; r < 60; r++) {
        long long s = check % n;
        long long d = (check / 7) % n;
        int ok = valid_path(n, graphs[check % 5], m, s, d);
        check = (check * 31 + (ok ? 7 : 3)) % 1000000007;
    }
    printf("60 calls: checksum %lld\n", check);
    for (int g = 0; g < 5; g++) free(graphs[g]);
    return 0;
}

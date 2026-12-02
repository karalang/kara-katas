// LeetCode #2685: Count the Number of Complete Components -- benchmark.
// The ★ arm's union-find: each root counts its component's vertices and
// edges. The same workload as components.kara, components.rs,
// go-seq/main.go and components.py.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find(int64_t *parent, int64_t v) {
    while (parent[v] != v) {
        parent[v] = parent[parent[v]];
        v = parent[v];
    }
    return v;
}

static int64_t count_complete_components(int64_t n, const int64_t (*edges)[2], int64_t e) {
    int64_t *parent = malloc(n * sizeof *parent);
    int64_t *vertices = calloc(n, sizeof *vertices);
    int64_t *links = calloc(n, sizeof *links);
    for (int64_t v = 0; v < n; v++) parent[v] = v;
    for (int64_t i = 0; i < e; i++) {
        int64_t a = find(parent, edges[i][0]);
        int64_t b = find(parent, edges[i][1]);
        if (a != b) parent[a] = b;
    }
    for (int64_t v = 0; v < n; v++) vertices[find(parent, v)]++;
    for (int64_t i = 0; i < e; i++) links[find(parent, edges[i][0])]++;
    int64_t complete = 0;
    for (int64_t v = 0; v < n; v++)
        if (vertices[v] > 0 && links[v] == vertices[v] * (vertices[v] - 1) / 2) complete++;
    free(parent);
    free(vertices);
    free(links);
    return complete;
}

static int64_t seed = 2685;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t n = 100000;
    int64_t (*pairs)[2] = malloc(sizeof *pairs * 10 * n);
    int64_t np = 0;
    int64_t start = 0;
    while (start < n) {
        int64_t size = next_random() % 5 + 1;
        if (size > n - start) size = n - start;
        for (int64_t a = start; a < start + size; a++)
            for (int64_t b = a + 1; b < start + size; b++) {
                pairs[np][0] = a;
                pairs[np][1] = b;
                np++;
            }
        start += size;
    }
    bool *present = malloc(np * sizeof *present);
    for (int64_t k = 0; k < np; k++) present[k] = next_random() % 10 < 9;
    int64_t (*edges)[2] = malloc(sizeof *edges * np);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 60; pass++) {
        for (int i = 0; i < 2000; i++) {
            int64_t k = next_random() % np;
            present[k] = !present[k];
        }
        int64_t e = 0;
        for (int64_t k = 0; k < np; k++)
            if (present[k]) {
                edges[e][0] = pairs[k][0];
                edges[e][1] = pairs[k][1];
                e++;
            }
        check = (check * 1009 + count_complete_components(n, (const int64_t (*)[2])edges, e) + pass) % 1000000007;
    }
    printf("60 passes over %lld vertices in %lld possible edges: checksum %lld\n", (long long)n, (long long)np, (long long)check);
    free(pairs);
    free(present);
    free(edges);
    return 0;
}

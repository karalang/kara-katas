// LeetCode #2699: Modify Graph Edge Weights -- the ★ arm in C, benched:
// every -1 edge first at 2 * 10^9, then set to 1 one at a time until the
// shortest path reaches the target, the same workload as weights.kara.
// The adjacency is a CSR array and the heap a binary heap of pairs.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BIG 2000000000LL

typedef struct { int64_t d; int64_t v; } item;

static int less(item a, item b) { return a.d < b.d || (a.d == b.d && a.v < b.v); }

static void heap_push(item *h, int64_t *len, item x) {
    int64_t i = (*len)++;
    h[i] = x;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (!less(h[i], h[p])) break;
        item t = h[i]; h[i] = h[p]; h[p] = t;
        i = p;
    }
}

static item heap_pop(item *h, int64_t *len) {
    item top = h[0];
    h[0] = h[--(*len)];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < *len && less(h[l], h[m])) m = l;
        if (r < *len && less(h[r], h[m])) m = r;
        if (m == i) break;
        item t = h[i]; h[i] = h[m]; h[m] = t;
        i = m;
    }
    return top;
}

static int64_t shortest(int64_t n, int64_t (*edges)[3], int64_t m, int64_t source, int64_t destination) {
    int64_t *start = calloc(n + 1, sizeof(int64_t));
    int64_t *to = malloc(sizeof(int64_t) * 2 * m);
    int64_t *wt = malloc(sizeof(int64_t) * 2 * m);
    for (int64_t i = 0; i < m; i++) { start[edges[i][0] + 1]++; start[edges[i][1] + 1]++; }
    for (int64_t i = 0; i < n; i++) start[i + 1] += start[i];
    int64_t *fill = malloc(sizeof(int64_t) * n);
    memcpy(fill, start, sizeof(int64_t) * n);
    for (int64_t i = 0; i < m; i++) {
        int64_t a = edges[i][0], b = edges[i][1];
        to[fill[a]] = b; wt[fill[a]++] = edges[i][2];
        to[fill[b]] = a; wt[fill[b]++] = edges[i][2];
    }
    int64_t *dist = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) dist[i] = BIG * 1000;
    dist[source] = 0;
    item *heap = malloc(sizeof(item) * (2 * m + 1));
    int64_t len = 0;
    heap_push(heap, &len, (item){0, source});
    while (len > 0) {
        item it = heap_pop(heap, &len);
        if (it.d > dist[it.v]) continue;
        for (int64_t j = start[it.v]; j < start[it.v + 1]; j++) {
            int64_t u = to[j], nd = it.d + wt[j];
            if (nd < dist[u]) { dist[u] = nd; heap_push(heap, &len, (item){nd, u}); }
        }
    }
    int64_t r = dist[destination];
    free(start); free(to); free(wt); free(fill); free(dist); free(heap);
    return r;
}

// fills out and returns 1, or returns 0 for the empty answer
static int modified_graph_edges(int64_t n, int64_t (*edges)[3], int64_t m, int64_t source, int64_t destination,
                                int64_t target, int64_t (*out)[3]) {
    for (int64_t i = 0; i < m; i++) {
        out[i][0] = edges[i][0]; out[i][1] = edges[i][1];
        out[i][2] = edges[i][2] == -1 ? BIG : edges[i][2];
    }
    int64_t d = shortest(n, out, m, source, destination);
    if (d < target) return 0;
    if (d == target) return 1;
    for (int64_t k = 0; k < m; k++) {
        if (edges[k][2] != -1) continue;
        out[k][2] = 1;
        d = shortest(n, out, m, source, destination);
        if (d <= target) { out[k][2] += target - d; return 1; }
    }
    return 0;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 150, seed = 2699, m = 0;
    char *used = calloc(n * n, 1);
    int64_t (*edges)[3] = malloc(sizeof(int64_t[3]) * 600);
    for (int i = 0; i < 600; i++) {
        int64_t a = place(&seed, n), b = place(&seed, n);
        if (a == b || used[a * n + b]) continue;
        used[a * n + b] = 1; used[b * n + a] = 1;
        int64_t w = place(&seed, 6) == 0 ? -1 : 1 + place(&seed, 1000);
        edges[m][0] = a; edges[m][1] = b; edges[m][2] = w; m++;
    }
    int64_t (*out)[3] = malloc(sizeof(int64_t[3]) * m);
    int64_t check = 0;
    for (int64_t p = 0; p < 1000; p++) {
        int64_t source = place(&seed, n);
        int64_t destination = (source + 1 + place(&seed, n - 1)) % n;
        int64_t target = 1 + place(&seed, 800);
        int64_t s = 0;
        if (modified_graph_edges(n, edges, m, source, destination, target, out)) {
            s = m;
            for (int64_t i = 0; i < m; i++) s += out[i][2];
        }
        check = (check * 1009 + s % 1000000007 + p) % 1000000007;
    }
    printf("1000 passes over %lld edges: checksum %lld\n", (long long)m, (long long)check);
    free(used); free(edges); free(out);
    return 0;
}

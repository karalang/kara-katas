// LeetCode #3123 bench -- the ★ arm: Dijkstra from node 0 and from node
// n - 1 with a smallest-first binary heap of (distance, node); an edge is
// on a shortest path when one end's distance, its weight and the other
// end's distance from n - 1 add up to the shortest.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t d, u; } Item;
typedef struct { Item *items; int64_t len, cap; } Heap;

static bool less(Item a, Item b) { return a.d < b.d || (a.d == b.d && a.u < b.u); }

static void heap_push(Heap *h, Item x) {
    if (h->len == h->cap) {
        h->cap = h->cap ? 2 * h->cap : 64;
        h->items = realloc(h->items, sizeof(Item) * (size_t)h->cap);
    }
    int64_t i = h->len++;
    h->items[i] = x;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (!less(h->items[i], h->items[p])) break;
        Item t = h->items[i]; h->items[i] = h->items[p]; h->items[p] = t;
        i = p;
    }
}

static Item heap_pop(Heap *h) {
    Item top = h->items[0];
    h->items[0] = h->items[--h->len];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, s = i;
        if (l < h->len && less(h->items[l], h->items[s])) s = l;
        if (r < h->len && less(h->items[r], h->items[s])) s = r;
        if (s == i) break;
        Item t = h->items[i]; h->items[i] = h->items[s]; h->items[s] = t;
        i = s;
    }
    return top;
}

// adjacency as offsets into flat arrays
static void distances(int64_t n, const int64_t *off, const int64_t *to, const int64_t *wt, int64_t from, int64_t *dist) {
    for (int64_t i = 0; i < n; i++) dist[i] = INT64_MAX;
    Heap h = {0};
    dist[from] = 0;
    heap_push(&h, (Item){0, from});
    while (h.len > 0) {
        Item it = heap_pop(&h);
        if (it.d > dist[it.u]) continue;
        for (int64_t k = off[it.u]; k < off[it.u + 1]; k++) {
            int64_t v = to[k], nd = it.d + wt[k];
            if (nd < dist[v]) {
                dist[v] = nd;
                heap_push(&h, (Item){nd, v});
            }
        }
    }
    free(h.items);
}

static void find_answer(int64_t n, int64_t m, const int64_t (*edges)[3], bool *on) {
    int64_t *deg = calloc((size_t)n + 1, sizeof(int64_t));
    for (int64_t i = 0; i < m; i++) { deg[edges[i][0]]++; deg[edges[i][1]]++; }
    int64_t *off = malloc(sizeof(int64_t) * (size_t)(n + 1));
    off[0] = 0;
    for (int64_t i = 0; i < n; i++) off[i + 1] = off[i] + deg[i];
    int64_t *fill = calloc((size_t)n, sizeof(int64_t));
    int64_t *to = malloc(sizeof(int64_t) * (size_t)(2 * m)), *wt = malloc(sizeof(int64_t) * (size_t)(2 * m));
    for (int64_t i = 0; i < m; i++) {
        int64_t a = edges[i][0], b = edges[i][1], w = edges[i][2];
        to[off[a] + fill[a]] = b; wt[off[a] + fill[a]++] = w;
        to[off[b] + fill[b]] = a; wt[off[b] + fill[b]++] = w;
    }
    int64_t *start = malloc(sizeof(int64_t) * (size_t)n), *end = malloc(sizeof(int64_t) * (size_t)n);
    distances(n, off, to, wt, 0, start);
    distances(n, off, to, wt, n - 1, end);
    int64_t shortest = start[n - 1];
    for (int64_t i = 0; i < m; i++) {
        int64_t a = edges[i][0], b = edges[i][1], w = edges[i][2];
        bool f = start[a] != INT64_MAX && end[b] != INT64_MAX && start[a] + w + end[b] == shortest;
        bool g = start[b] != INT64_MAX && end[a] != INT64_MAX && start[b] + w + end[a] == shortest;
        on[i] = shortest != INT64_MAX && (f || g);
    }
    free(deg); free(off); free(fill); free(to); free(wt); free(start); free(end);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 6, n = 30000, m = 150000, seed = 3123;
    int64_t (**graphs)[3] = malloc(sizeof(*graphs) * (size_t)count);
    for (int64_t g = 0; g < count; g++) {
        graphs[g] = malloc(sizeof(int64_t[3]) * (size_t)m);
        int64_t len = 0;
        while (len < m) {
            int64_t a = next_random(&seed) % n;
            int64_t b = next_random(&seed) % n;
            if (a != b) {
                graphs[g][len][0] = a;
                graphs[g][len][1] = b;
                graphs[g][len][2] = 1 + next_random(&seed) % 4;
                len++;
            }
        }
    }
    bool *on = malloc(sizeof(bool) * (size_t)m);
    int64_t check = 0;
    for (int64_t g = 0; g < count; g++) {
        find_answer(n, m, (const int64_t (*)[3])graphs[g], on);
        for (int64_t i = 0; i < m; i++)
            if (on[i]) check = (check * 31 + i + 1) % 1000000007;
    }
    printf("%lld graphs of %lld nodes and %lld edges: checksum %lld\n", (long long)count, (long long)n, (long long)m, (long long)check);
    for (int64_t g = 0; g < count; g++) free(graphs[g]);
    free(graphs);
    free(on);
    return 0;
}

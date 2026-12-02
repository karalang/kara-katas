// LeetCode #2642: Design Graph With Shortest Path Calculator -- the ★ arm
// in C, benched: lists of outgoing edges in growable arrays, each question
// answered by Dijkstra's search with a binary heap of (distance, node)
// pairs, and the same workload as graph.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100

typedef struct { int64_t to, cost; } Edge;
typedef struct { Edge *items; int64_t len, cap; } List;
typedef struct { int64_t d, v; } Entry;

static List out[N];
static Entry *heap;
static int64_t heap_len, heap_cap;

static int64_t seed = 2642;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static void add_edge(int64_t u, int64_t v, int64_t cost) {
    List *l = &out[u];
    if (l->len == l->cap) {
        l->cap = l->cap ? 2 * l->cap : 4;
        l->items = realloc(l->items, l->cap * sizeof(Edge));
    }
    l->items[l->len++] = (Edge){v, cost};
}

static int less(Entry a, Entry b) { return a.d < b.d || (a.d == b.d && a.v < b.v); }

static void push(Entry e) {
    if (heap_len == heap_cap) {
        heap_cap = heap_cap ? 2 * heap_cap : 64;
        heap = realloc(heap, heap_cap * sizeof(Entry));
    }
    int64_t i = heap_len++;
    while (i > 0 && less(e, heap[(i - 1) / 2])) {
        heap[i] = heap[(i - 1) / 2];
        i = (i - 1) / 2;
    }
    heap[i] = e;
}

static Entry pop(void) {
    Entry top = heap[0], last = heap[--heap_len];
    int64_t i = 0;
    for (;;) {
        int64_t c = 2 * i + 1;
        if (c >= heap_len) break;
        if (c + 1 < heap_len && less(heap[c + 1], heap[c])) c++;
        if (!less(heap[c], last)) break;
        heap[i] = heap[c];
        i = c;
    }
    heap[i] = last;
    return top;
}

static int64_t shortest_path(int64_t from, int64_t to) {
    int64_t dist[N];
    for (int i = 0; i < N; i++) dist[i] = -1;
    heap_len = 0;
    push((Entry){0, from});
    while (heap_len > 0) {
        Entry e = pop();
        if (dist[e.v] >= 0) continue;
        dist[e.v] = e.d;
        if (e.v == to) return e.d;
        List *l = &out[e.v];
        for (int64_t k = 0; k < l->len; k++)
            if (dist[l->items[k].to] < 0) push((Entry){e.d + l->items[k].cost, l->items[k].to});
    }
    return -1;
}

int main(void) {
    static int64_t free_u[N * N], free_v[N * N];
    int64_t free_len = 0;
    for (int64_t u = 0; u < N; u++)
        for (int64_t v = 0; v < N; v++)
            if (u != v) {
                free_u[free_len] = u;
                free_v[free_len++] = v;
            }
    for (int k = 0; k < 1000; k++) {
        int64_t i = wide() % free_len;
        int64_t u = free_u[i], v = free_v[i];
        free_u[i] = free_u[--free_len];
        free_v[i] = free_v[free_len];
        add_edge(u, v, wide() % 1000000 + 1);
    }
    int64_t check = 0;
    for (int64_t q = 0; q < 60000; q++) {
        if (q % 100 == 0) {
            int64_t i = wide() % free_len;
            int64_t u = free_u[i], v = free_v[i];
            free_u[i] = free_u[--free_len];
            free_v[i] = free_v[free_len];
            add_edge(u, v, wide() % 1000000 + 1);
        }
        int64_t a = next_random() % N;
        int64_t b = next_random() % N;
        check = (check * 31 + shortest_path(a, b) + 1 + q) % 1000000007;
    }
    printf("60000 questions over 100 nodes: checksum %lld\n", (long long)check);
    return 0;
}

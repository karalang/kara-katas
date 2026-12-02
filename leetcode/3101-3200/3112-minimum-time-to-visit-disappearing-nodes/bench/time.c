// LeetCode #3112 bench -- the ★ arm: Dijkstra with a smallest-first
// heap of (time, node), an arrival kept only while it is earlier than
// the node's deadline.
#include <stdio.h>
#include <stdlib.h>

typedef struct { long long t; long u; } entry;

// a binary min-heap on (time, node)
static int less(entry a, entry b) { return a.t < b.t || (a.t == b.t && a.u < b.u); }

static void heap_push(entry *h, long *size, entry e) {
    long i = (*size)++;
    h[i] = e;
    while (i > 0 && less(h[i], h[(i - 1) / 2])) {
        entry s = h[i]; h[i] = h[(i - 1) / 2]; h[(i - 1) / 2] = s;
        i = (i - 1) / 2;
    }
}

static entry heap_pop(entry *h, long *size) {
    entry top = h[0];
    h[0] = h[--(*size)];
    long i = 0;
    for (;;) {
        long l = 2 * i + 1, r = l + 1, best = i;
        if (l < *size && less(h[l], h[best])) best = l;
        if (r < *size && less(h[r], h[best])) best = r;
        if (best == i) break;
        entry s = h[i]; h[i] = h[best]; h[best] = s;
        i = best;
    }
    return top;
}

static void minimum_time(long n, const long long *edges, long m, const long long *disappear, long long *time) {
    // adjacency lists in compressed rows: each edge both ways
    long *start = calloc(n + 1, sizeof(long));
    for (long i = 0; i < m; i++) {
        start[edges[3 * i] + 1]++;
        start[edges[3 * i + 1] + 1]++;
    }
    for (long i = 0; i < n; i++) start[i + 1] += start[i];
    long *fill = malloc(sizeof(long) * n);
    for (long i = 0; i < n; i++) fill[i] = start[i];
    long *to = malloc(sizeof(long) * 2 * m);
    long long *len = malloc(sizeof(long long) * 2 * m);
    for (long i = 0; i < m; i++) {
        long u = edges[3 * i], v = edges[3 * i + 1];
        to[fill[u]] = v; len[fill[u]++] = edges[3 * i + 2];
        to[fill[v]] = u; len[fill[v]++] = edges[3 * i + 2];
    }
    for (long i = 0; i < n; i++) time[i] = -1;
    time[0] = 0;
    entry *heap = malloc(sizeof(entry) * (2 * m + 1));
    long size = 0;
    heap_push(heap, &size, (entry){0, 0});
    while (size > 0) {
        entry e = heap_pop(heap, &size);
        if (e.t > time[e.u]) continue;
        for (long k = start[e.u]; k < start[e.u + 1]; k++) {
            long v = to[k];
            long long arrive = e.t + len[k];
            if (arrive < disappear[v] && (time[v] == -1 || arrive < time[v])) {
                time[v] = arrive;
                heap_push(heap, &size, (entry){arrive, v});
            }
        }
    }
    free(heap); free(len); free(to); free(fill); free(start);
}

static long long seed = 3112;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 4;
    const long n = 100000, m = 200000;
    long long *edges = malloc(sizeof(long long) * 3 * m * count);
    long long *disappear = malloc(sizeof(long long) * n * count);
    for (int c = 0; c < count; c++) {
        for (long i = 0; i < m; i++) {
            long long a = next_random(), b = next_random();
            long long u = (a * 32768 + b) % n;
            long long x = next_random(), y = next_random();
            long long v = (x * 32768 + y) % n;
            long long *e = edges + 3 * (c * m + i);
            e[0] = u; e[1] = v; e[2] = 1 + next_random() % 1000;
        }
        for (long i = 0; i < n; i++) disappear[c * n + i] = 1 + next_random() % 10000;
    }
    long long *time = malloc(sizeof(long long) * n);
    long long check = 0;
    for (int c = 0; c < count; c++) {
        minimum_time(n, edges + 3 * c * m, m, disappear + c * n, time);
        for (long i = 0; i < n; i++) check = (check * 31 + time[i] + 1) % 1000000007;
    }
    printf("%d graphs of %ld nodes and %ld edges: checksum %lld\n", count, n, m, check);
    free(time); free(disappear); free(edges);
    return 0;
}

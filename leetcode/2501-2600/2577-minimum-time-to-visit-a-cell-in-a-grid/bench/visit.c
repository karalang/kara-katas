/* LeetCode #2577: Minimum Time to Visit a Cell In a Grid -- the ★ arm's
 * Dijkstra, benched; mirrors visit.kara. A binary min-heap of (time,
 * row, column), ordered as the tuples are. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 10
#define S 200

typedef struct { int64_t t, r, c; } Entry;

static int less(Entry a, Entry b) {
    if (a.t != b.t) return a.t < b.t;
    if (a.r != b.r) return a.r < b.r;
    return a.c < b.c;
}

typedef struct { Entry *v; size_t len, cap; } Heap;

static void push(Heap *h, Entry e) {
    if (h->len == h->cap) {
        h->cap = h->cap ? h->cap * 2 : 64;
        h->v = realloc(h->v, h->cap * sizeof(Entry));
    }
    size_t i = h->len++;
    h->v[i] = e;
    while (i > 0) {
        size_t p = (i - 1) / 2;
        if (!less(h->v[i], h->v[p])) break;
        Entry t = h->v[i]; h->v[i] = h->v[p]; h->v[p] = t;
        i = p;
    }
}

static Entry pop(Heap *h) {
    Entry top = h->v[0];
    h->v[0] = h->v[--h->len];
    size_t i = 0;
    for (;;) {
        size_t l = 2 * i + 1, r = l + 1, s = i;
        if (l < h->len && less(h->v[l], h->v[s])) s = l;
        if (r < h->len && less(h->v[r], h->v[s])) s = r;
        if (s == i) break;
        Entry t = h->v[i]; h->v[i] = h->v[s]; h->v[s] = t;
        i = s;
    }
    return top;
}

static int64_t minimum_time(int64_t grid[S][S]) {
    if (grid[0][1] > 1 && grid[1][0] > 1) return -1;
    static int64_t best[S][S];
    for (int r = 0; r < S; r++)
        for (int c = 0; c < S; c++) best[r][c] = INT64_MAX;
    Heap h = {0};
    best[0][0] = 0;
    push(&h, (Entry){0, 0, 0});
    static const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    int64_t answer = -1;
    while (h.len > 0) {
        Entry e = pop(&h);
        if (e.r == S - 1 && e.c == S - 1) { answer = e.t; break; }
        if (e.t > best[e.r][e.c]) continue;
        for (int d = 0; d < 4; d++) {
            int64_t nr = e.r + dr[d], nc = e.c + dc[d];
            if (nr < 0 || nr >= S || nc < 0 || nc >= S) continue;
            int64_t arrive = e.t + 1;
            if (arrive < grid[nr][nc]) arrive = grid[nr][nc] + (grid[nr][nc] - arrive) % 2;
            if (arrive < best[nr][nc]) {
                best[nr][nc] = arrive;
                push(&h, (Entry){arrive, nr, nc});
            }
        }
    }
    free(h.v);
    return answer;
}

static int64_t seed = 2577;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t grids[COUNT][S][S];
    for (int g = 0; g < COUNT; g++) {
        for (int r = 0; r < S; r++)
            for (int c = 0; c < S; c++) grids[g][r][c] = next_random() % 2001;
        grids[g][0][0] = 0;
        grids[g][0][1] = 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int g = 0; g < COUNT; g++) {
            int64_t r = next_random() % S;
            int64_t c = next_random() % S;
            if (r + c > 1) grids[g][r][c] = next_random() % 2001;
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++)
            check = (check * 31 + minimum_time(grids[(start + i) % COUNT]) + pass) % 1000000007;
    }
    printf("10 passes over 10 grids of 200 by 200: checksum %lld\n", (long long)check);
    return 0;
}

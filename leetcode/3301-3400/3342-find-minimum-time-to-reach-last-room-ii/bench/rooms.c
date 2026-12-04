// LeetCode #3342 -- the bench in C, the ★ arm, Dijkstra over the rooms:
// a binary heap of (time, row, column), smallest time first. Stepping into a
// neighbour waits until that room opens, then takes 1 second out of a
// room whose row and column add up to an even number and 2 out of an
// odd one. The first time the last room comes off the heap is the
// answer.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define GRIDS 20
#define SIDE 300

typedef struct {
    int64_t time, r, c;
} Entry;

typedef struct {
    Entry *data;
    int64_t len, cap;
} Heap;

static int less(Entry a, Entry b) {
    if (a.time != b.time) return a.time < b.time;
    if (a.r != b.r) return a.r < b.r;
    return a.c < b.c;
}

static void heap_push(Heap *h, Entry e) {
    if (h->len == h->cap) {
        h->cap = h->cap ? h->cap * 2 : 16;
        h->data = realloc(h->data, h->cap * sizeof(Entry));
    }
    int64_t i = h->len++;
    h->data[i] = e;
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (!less(h->data[i], h->data[p])) break;
        Entry t = h->data[i];
        h->data[i] = h->data[p];
        h->data[p] = t;
        i = p;
    }
}

static Entry heap_pop(Heap *h) {
    Entry top = h->data[0];
    h->data[0] = h->data[--h->len];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, s = i;
        if (l < h->len && less(h->data[l], h->data[s])) s = l;
        if (r < h->len && less(h->data[r], h->data[s])) s = r;
        if (s == i) break;
        Entry t = h->data[i];
        h->data[i] = h->data[s];
        h->data[s] = t;
        i = s;
    }
    return top;
}

static int64_t min_time_to_reach(int64_t move_time[SIDE][SIDE], int64_t n, int64_t m) {
    static int64_t best[SIDE][SIDE];
    for (int64_t r = 0; r < n; r++)
        for (int64_t c = 0; c < m; c++) best[r][c] = INT64_MAX;
    best[0][0] = 0;
    Heap h = {0};
    heap_push(&h, (Entry){0, 0, 0});
    const int64_t dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int64_t answer = -1;
    while (h.len > 0) {
        Entry e = heap_pop(&h);
        if (e.r == n - 1 && e.c == m - 1) {
            answer = e.time;
            break;
        }
        if (e.time > best[e.r][e.c]) continue;
        int64_t cost = (e.r + e.c) % 2 == 0 ? 1 : 2;
        for (int k = 0; k < 4; k++) {
            int64_t nr = e.r + dr[k], nc = e.c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m) {
                int64_t arrive = (e.time > move_time[nr][nc] ? e.time : move_time[nr][nc]) + cost;
                if (arrive < best[nr][nc]) {
                    best[nr][nc] = arrive;
                    heap_push(&h, (Entry){arrive, nr, nc});
                }
            }
        }
    }
    free(h.data);
    return answer >= 0 ? answer : best[n - 1][m - 1];
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 20 grids of 300 by 300 rooms, all drawn before any is answered,
    // with times from 0 to a top of 0 to 9999
    int64_t seed = 3342;
    int64_t(*grids)[SIDE][SIDE] = malloc(sizeof(int64_t[GRIDS][SIDE][SIDE]));
    for (int g = 0; g < GRIDS; g++) {
        int64_t top = next_random(&seed) % 10000;
        for (int r = 0; r < SIDE; r++)
            for (int c = 0; c < SIDE; c++) grids[g][r][c] = next_random(&seed) % (top + 1);
    }
    int64_t total = 0, check = 0;
    for (int g = 0; g < GRIDS; g++) {
        int64_t time = min_time_to_reach(grids[g], SIDE, SIDE);
        total += time;
        check = (check * 31 + time) % 1000000007;
    }
    printf("%d grids of 300 by 300: sum %lld, checksum %lld\n", GRIDS, (long long)total, (long long)check);
    free(grids);
    return 0;
}

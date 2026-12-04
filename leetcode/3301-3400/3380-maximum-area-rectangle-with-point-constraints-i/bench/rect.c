// LeetCode #3380 -- the bench in C, the ★ arm: a rectangle is fixed by its
// lower-left and upper-right corners; for each such pair of points, the
// other two corners must be points too, found in a hash set of its own
// (open addressing, grown at half full, as a set grows, made and freed
// each call), and no other point may lie inside the rectangle or on its
// edges. The largest area kept.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *xs, *ys;
    char *used;
    int64_t cap, len;
} Set;

static uint64_t mix(int64_t x, int64_t y) {
    uint64_t h = (uint64_t)x * 0x9E3779B97F4A7C15ull ^ (uint64_t)y * 0xC2B2AE3D27D4EB4Full;
    return h ^ (h >> 31);
}

static void set_init(Set *s, int64_t cap) {
    s->cap = cap;
    s->len = 0;
    s->xs = malloc(cap * sizeof(int64_t));
    s->ys = malloc(cap * sizeof(int64_t));
    s->used = calloc(cap, 1);
}

static void set_free(Set *s) {
    free(s->xs);
    free(s->ys);
    free(s->used);
}

static void set_insert(Set *s, int64_t x, int64_t y);

static void set_grow(Set *s) {
    Set bigger;
    set_init(&bigger, s->cap * 2);
    for (int64_t i = 0; i < s->cap; i++)
        if (s->used[i]) set_insert(&bigger, s->xs[i], s->ys[i]);
    set_free(s);
    *s = bigger;
}

static void set_insert(Set *s, int64_t x, int64_t y) {
    if (2 * (s->len + 1) > s->cap) set_grow(s);
    int64_t i = (int64_t)(mix(x, y) & (uint64_t)(s->cap - 1));
    while (s->used[i]) {
        if (s->xs[i] == x && s->ys[i] == y) return;
        i = (i + 1) & (s->cap - 1);
    }
    s->used[i] = 1;
    s->xs[i] = x;
    s->ys[i] = y;
    s->len++;
}

static int set_contains(const Set *s, int64_t x, int64_t y) {
    int64_t i = (int64_t)(mix(x, y) & (uint64_t)(s->cap - 1));
    while (s->used[i]) {
        if (s->xs[i] == x && s->ys[i] == y) return 1;
        i = (i + 1) & (s->cap - 1);
    }
    return 0;
}

static int64_t max_rectangle_area(int64_t (*points)[2], int64_t n) {
    Set at;
    set_init(&at, 8);
    for (int64_t i = 0; i < n; i++) set_insert(&at, points[i][0], points[i][1]);
    int64_t best = -1;
    for (int64_t a = 0; a < n; a++) {
        for (int64_t b = 0; b < n; b++) {
            int64_t x1 = points[a][0], y1 = points[a][1], x2 = points[b][0], y2 = points[b][1];
            if (x1 >= x2 || y1 >= y2) continue;
            if (!set_contains(&at, x1, y2) || !set_contains(&at, x2, y1)) continue;
            int64_t within = 0;
            for (int64_t i = 0; i < n; i++)
                if (points[i][0] >= x1 && points[i][0] <= x2 && points[i][1] >= y1 && points[i][1] <= y2) within++;
            if (within == 4) {
                int64_t area = (x2 - x1) * (y2 - y1);
                if (area > best) best = area;
            }
        }
    }
    set_free(&at);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

// a point from 0 to top in each coordinate, not yet among the points
static void fresh(int64_t *seed, int64_t (*points)[2], int64_t n, int64_t top, int64_t out[2]) {
    for (;;) {
        int64_t x = next_random(seed) % (top + 1);
        int64_t y = next_random(seed) % (top + 1);
        int taken = 0;
        for (int64_t i = 0; i < n; i++)
            if (points[i][0] == x && points[i][1] == y) taken = 1;
        if (!taken) {
            out[0] = x;
            out[1] = y;
            return;
        }
    }
}

int main(void) {
    // 10 points, the constraints' most, on a grid from 0 to 4 so that
    // rectangles are common, drawn once; then 300000 rounds, the r-th moving
    // one point to a place no point holds and answering again
    int64_t seed = 3380;
    int64_t points[10][2];
    for (int64_t n = 0; n < 10; n++) fresh(&seed, points, n, 4, points[n]);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 300000; r++) {
        int64_t p[2];
        fresh(&seed, points, 10, 4, p);
        points[r % 10][0] = p[0];
        points[r % 10][1] = p[1];
        int64_t got = max_rectangle_area(points, 10);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("300000 rounds over 10 points: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

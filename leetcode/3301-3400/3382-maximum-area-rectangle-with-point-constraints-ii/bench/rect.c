// LeetCode #3382 bench -- mirrors rect.kara: the points swept column by
// column, a Fenwick tree over the y ranks counting the points passed, and
// a hash table of its own (open addressing, grown at half full) keeping
// each pair of points next to each other in a column, with the count
// between them when last seen.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int64_t x, y; } Point;

static int by_xy(const void *a, const void *b) {
    const Point *p = a, *q = b;
    if (p->x != q->x) return p->x < q->x ? -1 : 1;
    if (p->y != q->y) return p->y < q->y ? -1 : 1;
    return 0;
}

static int by_value(const void *a, const void *b) {
    int64_t p = *(const int64_t *)a, q = *(const int64_t *)b;
    return p < q ? -1 : p > q;
}

static void add(int64_t *tree, int64_t len, int64_t rank) {
    for (int64_t i = rank + 1; i < len; i += i & -i) tree[i]++;
}

static int64_t below(const int64_t *tree, int64_t rank) {
    int64_t sum = 0;
    for (int64_t i = rank; i > 0; i -= i & -i) sum += tree[i];
    return sum;
}

typedef struct { int64_t lo, hi, x, seen; int used; } Slot;
typedef struct { Slot *slots; int64_t cap, len; } Table;

static uint64_t mix(int64_t lo, int64_t hi) {
    uint64_t h = (uint64_t)lo * 0x9E3779B97F4A7C15ull ^ (uint64_t)hi * 0xC2B2AE3D27D4EB4Full;
    return h ^ (h >> 31);
}

static Slot *find(Table *t, int64_t lo, int64_t hi) {
    uint64_t i = mix(lo, hi) & (uint64_t)(t->cap - 1);
    while (t->slots[i].used && (t->slots[i].lo != lo || t->slots[i].hi != hi)) i = (i + 1) & (uint64_t)(t->cap - 1);
    return &t->slots[i];
}

static void put(Table *t, int64_t lo, int64_t hi, int64_t x, int64_t seen) {
    if (2 * (t->len + 1) > t->cap) {
        Table bigger = {calloc((size_t)(2 * t->cap), sizeof(Slot)), 2 * t->cap, 0};
        for (int64_t i = 0; i < t->cap; i++)
            if (t->slots[i].used) put(&bigger, t->slots[i].lo, t->slots[i].hi, t->slots[i].x, t->slots[i].seen);
        free(t->slots);
        *t = bigger;
    }
    Slot *s = find(t, lo, hi);
    if (!s->used) t->len++;
    *s = (Slot){lo, hi, x, seen, 1};
}

static int64_t rank_of(const int64_t *ys, int64_t m, int64_t y) {
    int64_t lo = 0, hi = m;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (ys[mid] < y) lo = mid + 1; else hi = mid;
    }
    return lo;
}

static int64_t max_rectangle_area(const int64_t *x_coord, const int64_t *y_coord, int64_t n) {
    int64_t *ys = malloc((size_t)n * sizeof(int64_t));
    memcpy(ys, y_coord, (size_t)n * sizeof(int64_t));
    qsort(ys, (size_t)n, sizeof(int64_t), by_value);
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++)
        if (i == 0 || ys[i] != ys[m - 1]) ys[m++] = ys[i];
    Point *pts = malloc((size_t)n * sizeof(Point));
    for (int64_t i = 0; i < n; i++) pts[i] = (Point){x_coord[i], y_coord[i]};
    qsort(pts, (size_t)n, sizeof(Point), by_xy);
    int64_t *tree = calloc((size_t)(m + 1), sizeof(int64_t));
    int64_t *column = malloc((size_t)n * sizeof(int64_t));
    Table last = {calloc(16, sizeof(Slot)), 16, 0};
    int64_t best = -1;
    int found = 0;
    for (int64_t start = 0; start < n;) {
        int64_t x = pts[start].x, end = start;
        while (end < n && pts[end].x == x) end++;
        int64_t len = end - start;
        for (int64_t k = 0; k < len; k++) column[k] = rank_of(ys, m, pts[start + k].y);
        for (int64_t k = 1; k < len; k++) {
            int64_t lo = column[k - 1], hi = column[k];
            Slot *s = find(&last, lo, hi);
            if (s->used && below(tree, hi + 1) - below(tree, lo) == s->seen) {
                int64_t area = (x - s->x) * (ys[hi] - ys[lo]);
                if (!found || area > best) {
                    best = area;
                    found = 1;
                }
            }
        }
        for (int64_t k = 0; k < len; k++) add(tree, m + 1, column[k]);
        for (int64_t k = 1; k < len; k++) {
            int64_t lo = column[k - 1], hi = column[k];
            put(&last, lo, hi, x, below(tree, hi + 1) - below(tree, lo));
        }
        start = end;
    }
    free(ys);
    free(pts);
    free(tree);
    free(column);
    free(last.slots);
    return best;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 2 * 10^5 points, the constraints' most, a fifth of the places on a
    // 1000 by 1000 lattice 80000 apart, drawn once; then 5 rounds, the
    // r-th moving one point off the lattice to a y of its own and
    // answering again
    int64_t seed = 3382;
    int64_t n = 200000;
    char *seen = calloc(1000 * 1000, 1);
    int64_t *xs = malloc((size_t)n * sizeof(int64_t));
    int64_t *ys = malloc((size_t)n * sizeof(int64_t));
    int64_t count = 0;
    while (count < n) {
        int64_t a = next_random(&seed) % 1000;
        int64_t b = next_random(&seed) % 1000;
        if (!seen[a * 1000 + b]) {
            seen[a * 1000 + b] = 1;
            xs[count] = a * 80000;
            ys[count] = b * 80000;
            count++;
        }
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 5; r++) {
        int64_t i = (7919 * r + total % 1000) % n;
        ys[i] = ys[i] / 80000 * 80000 + 1 + r;
        int64_t got = max_rectangle_area(xs, ys, n);
        total += got;
        check = (check * 31 + got % 1000000007 + 1) % 1000000007;
    }
    printf("5 rounds over 200000 points: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(seen);
    free(xs);
    free(ys);
    return 0;
}

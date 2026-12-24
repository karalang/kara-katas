/* LeetCode #2613 bench -- C: the star arm, divide and
 * conquer closest pair in rotated coordinates
 * u = x + y, v = x - y, where Manhattan distance is
 * max(|du|, |dv|). Points are sorted by u and split in
 * half; a cross pair that could match or beat the best
 * distance has both points within that distance of the
 * dividing line in u and of each other in v, so the
 * strip around the line needs each point checked only
 * against the few following it in v; the recursion
 * leaves each segment sorted by v, merged through an
 * auxiliary array, so the strip is in v order without
 * re-sorting.
 * Pruning is <= against the current best, never <, and
 * the answer key is the whole (distance, i, j), so a
 * tying pair with smaller indices still wins.
 * Duplicated points are settled by a scan of the sorted
 * order first. O(n log n).
 *
 * Workload: 10 cases of 16384 points each, a 128x128
 * lattice with spacing 64 jittered by 0..31 in both
 * coordinates from the LCG, then shuffled. Generation
 * is inside the timed region for every implementation.
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

typedef struct {
    i64 x, y, idx;
} Point;

typedef struct {
    i64 dist, i, j;
} Best;

static i64 llabs_(i64 v) { return v < 0 ? -v : v; }

static void consider(Best *best, Point p, Point q) {
    i64 d = llabs_(p.x - q.x) + llabs_(p.y - q.y);
    i64 a = p.idx < q.idx ? p.idx : q.idx;
    i64 b = p.idx < q.idx ? q.idx : p.idx;
    if (d < best->dist ||
        (d == best->dist &&
         (a < best->i || (a == best->i && b < best->j)))) {
        best->dist = d;
        best->i = a;
        best->j = b;
    }
}

static i64 u_of(Point p) { return p.x + p.y; }
static i64 v_of(Point p) { return p.x - p.y; }

static int cmp_i64(i64 a, i64 b) {
    return (a > b) - (a < b);
}

static int cmp_u(const void *pa, const void *pb) {
    Point a = *(const Point *)pa;
    Point b = *(const Point *)pb;
    int c = cmp_i64(u_of(a), u_of(b));
    if (c != 0) return c;
    c = cmp_i64(v_of(a), v_of(b));
    if (c != 0) return c;
    return cmp_i64(a.idx, b.idx);
}


/* Returns 1 and fills *out when a duplicated point
 * exists in the u-sorted array. */
static int duplicate_pair(const Point *points, i64 n,
                          Best *out) {
    int found = 0;
    i64 start = 0;
    while (start < n) {
        i64 end = start + 1;
        while (end < n && points[end].x == points[start].x &&
               points[end].y == points[start].y) {
            end++;
        }
        if (end - start >= 2) {
            Best cand = {0, points[start].idx,
                         points[start + 1].idx};
            if (!found || cand.i < out->i ||
                (cand.i == out->i && cand.j < out->j)) {
                *out = cand;
                found = 1;
            }
        }
        start = end;
    }
    return found;
}


static int v_before(Point p, Point q) {
    if (v_of(p) != v_of(q)) return v_of(p) < v_of(q);
    if (u_of(p) != u_of(q)) return u_of(p) < u_of(q);
    return p.idx < q.idx;
}

/* points[lo..hi] enters sorted by u, leaves sorted
 * by v. */
static void closest(Point *points, Point *aux, i64 lo,
                    i64 hi, Best *best) {
    if (hi - lo <= 3) {
        for (i64 a = lo; a < hi; a++) {
            for (i64 b = a + 1; b < hi; b++) {
                consider(best, points[a], points[b]);
            }
        }
        for (i64 a = lo + 1; a < hi; a++) {
            Point key = points[a];
            i64 b = a;
            while (b > lo && v_before(key, points[b - 1])) {
                points[b] = points[b - 1];
                b--;
            }
            points[b] = key;
        }
        return;
    }
    i64 mid = (lo + hi) / 2;
    i64 line = u_of(points[mid]);
    closest(points, aux, lo, mid, best);
    closest(points, aux, mid, hi, best);
    i64 i = lo, j = mid, k = lo;
    while (i < mid && j < hi) {
        if (v_before(points[j], points[i])) {
            aux[k++] = points[j++];
        } else {
            aux[k++] = points[i++];
        }
    }
    while (i < mid) aux[k++] = points[i++];
    while (j < hi) aux[k++] = points[j++];
    for (i64 t = lo; t < hi; t++) points[t] = aux[t];
    Point *strip = malloc(sizeof(Point) * (size_t)(hi - lo));
    i64 m = 0;
    for (i64 t = lo; t < hi; t++) {
        if (llabs_(u_of(points[t]) - line) <= best->dist) {
            strip[m++] = points[t];
        }
    }
    for (i64 a = 0; a < m; a++) {
        i64 b = a + 1;
        while (b < m &&
               v_of(strip[b]) - v_of(strip[a]) <= best->dist) {
            consider(best, strip[a], strip[b]);
            b++;
        }
    }
    free(strip);
}

static void beautiful_pair(const i64 *nums1, const i64 *nums2,
                           i64 n, i64 *out_i, i64 *out_j) {
    Point *points = malloc(sizeof(Point) * (size_t)n);
    for (i64 i = 0; i < n; i++) {
        points[i].x = nums1[i];
        points[i].y = nums2[i];
        points[i].idx = i;
    }
    qsort(points, (size_t)n, sizeof(Point), cmp_u);
    Best best;
    if (!duplicate_pair(points, n, &best)) {
        best.dist = 4000000000000000000LL;
        best.i = 0;
        best.j = 0;
        Point *aux = malloc(sizeof(Point) * (size_t)n);
        closest(points, aux, 0, n, &best);
        free(aux);
    }
    *out_i = best.i;
    *out_j = best.j;
    free(points);
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static i64 fold(i64 check, i64 value) {
    return (check * 131 + value + 1) % 1000000007;
}

int main(void) {
    i64 seed = 2613;
    i64 check = 0;
    i64 n = 128 * 128;
    i64 *nums1 = malloc(sizeof(i64) * (size_t)n);
    i64 *nums2 = malloc(sizeof(i64) * (size_t)n);
    for (int tc = 0; tc < 10; tc++) {
        i64 pos = 0;
        for (i64 a = 0; a < 128; a++) {
            for (i64 b = 0; b < 128; b++) {
                nums1[pos] = a * 64 + next_random(&seed) % 32;
                nums2[pos] = b * 64 + next_random(&seed) % 32;
                pos++;
            }
        }
        for (i64 i = n - 1; i > 0; i--) {
            i64 j = next_random(&seed) % (i + 1);
            i64 tx = nums1[i];
            nums1[i] = nums1[j];
            nums1[j] = tx;
            i64 ty = nums2[i];
            nums2[i] = nums2[j];
            nums2[j] = ty;
        }
        i64 ai, aj;
        beautiful_pair(nums1, nums2, n, &ai, &aj);
        i64 d = llabs_(nums1[ai] - nums1[aj]) +
                llabs_(nums2[ai] - nums2[aj]);
        check = fold(check, ai);
        check = fold(check, aj);
        check = fold(check, d);
    }
    printf("10 jittered-lattice cases: checksum %lld\n",
           check);
    free(nums1);
    free(nums2);
    return 0;
}

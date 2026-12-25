/*
 * Bench for LeetCode #3588: the star arm on 20
 * cases of n = 100000 (the constraint
 * ceiling), generated in the loop: for case c
 * and index i, idx = (i * 7919 + c * 104729) %
 * 1000000 and the point is (idx % 1000 + 1,
 * idx / 1000 + 1) -- 7919 is coprime to
 * 1000000, so the points in a case are unique,
 * spread over a 1000-by-1000 grid with about
 * 100 points sharing each x and each y.
 * Generation is inside the timed region for
 * every implementation. The sink folds every
 * answer as check = (check * 131 + (got + 1) %
 * 1000000007) % 1000000007 and prints "20
 * cases: checksum N".
 *
 * The grouping maps are arrays indexed by the
 * coordinate itself, which the bench workload
 * bounds to 1..1000: by_x_lo[x]/by_x_hi[x] is
 * the y-span of the x-group, and symmetrically
 * for by_y. That is the same grouping
 * mechanism with the hash replaced by direct
 * indexing, as a C implementation would write
 * it for a bounded coordinate range.
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 max_triangle_area(const i64 *xs,
                             const i64 *ys,
                             i64 n) {
    if (n < 3) {
        return -1;
    }
    i64 by_x_lo[1001], by_x_hi[1001];
    i64 by_y_lo[1001], by_y_hi[1001];
    for (int v = 0; v <= 1000; v++) {
        by_x_lo[v] = 1000001;
        by_x_hi[v] = 0;
        by_y_lo[v] = 1000001;
        by_y_hi[v] = 0;
    }
    i64 min_x = xs[0], max_x = xs[0];
    i64 min_y = ys[0], max_y = ys[0];
    for (i64 i = 0; i < n; i++) {
        i64 x = xs[i], y = ys[i];
        if (x < min_x) min_x = x;
        if (x > max_x) max_x = x;
        if (y < min_y) min_y = y;
        if (y > max_y) max_y = y;
        if (y < by_x_lo[x]) by_x_lo[x] = y;
        if (y > by_x_hi[x]) by_x_hi[x] = y;
        if (x < by_y_lo[y]) by_y_lo[y] = x;
        if (x > by_y_hi[y]) by_y_hi[y] = x;
    }
    i64 best = 0;
    for (i64 x = 1; x <= 1000; x++) {
        if (by_x_hi[x] == 0) continue;
        i64 height = x - min_x;
        if (max_x - x > height) {
            height = max_x - x;
        }
        i64 cand = (by_x_hi[x] - by_x_lo[x])
            * height;
        if (cand > best) best = cand;
    }
    for (i64 y = 1; y <= 1000; y++) {
        if (by_y_hi[y] == 0) continue;
        i64 height = y - min_y;
        if (max_y - y > height) {
            height = max_y - y;
        }
        i64 cand = (by_y_hi[y] - by_y_lo[y])
            * height;
        if (cand > best) best = cand;
    }
    return best == 0 ? -1 : best;
}

int main(void) {
    i64 check = 0;
    i64 *xs = malloc(sizeof(i64) * 100000);
    i64 *ys = malloc(sizeof(i64) * 100000);
    for (i64 c = 0; c < 20; c++) {
        for (i64 i = 0; i < 100000; i++) {
            i64 idx = (i * 7919 + c * 104729)
                % 1000000;
            xs[i] = idx % 1000 + 1;
            ys[i] = idx / 1000 + 1;
        }
        i64 got = max_triangle_area(xs, ys,
                                    100000);
        check = (check * 131
            + (got + 1) % 1000000007)
            % 1000000007;
    }
    free(xs);
    free(ys);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}

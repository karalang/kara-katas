/*
 * Bench for LeetCode #3625: the
 * star arm on 20 queries, each
 * the 25x20 grid of 500 points
 * (the constraint ceiling),
 * point (j, i) for j in 0..25
 * and i in 0..20, regenerated
 * inside the loop. Generation
 * is inside the timed region for
 * every implementation. Each
 * query answers 63639398. The
 * sink folds every answer as
 * check = (check * 131 + got) %
 * 1000000007 and prints "20
 * cases: checksum N".
 *
 * C has no hash map, so the four
 * group counts live in small
 * open-addressing tables (linear
 * probing, capacity 524288, at
 * most C(500, 2) = 124750
 * segments in this workload);
 * the counting and combining are
 * the star arm's. Keys are the
 * same packed non-negative i64
 * values, so -1 marks an empty
 * slot, and a used-index list
 * per table makes clearing and
 * summing touch only live slots.
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

#define TABLE_CAP 524288

typedef struct {
    i64 *keys;
    i64 *counts;
    int *used;
    int used_len;
} Table;

static void table_init(Table *t) {
    t->keys = malloc(TABLE_CAP * sizeof(i64));
    t->counts = calloc(TABLE_CAP, sizeof(i64));
    t->used = malloc(TABLE_CAP * sizeof(int));
    t->used_len = 0;
    for (i64 i = 0; i < TABLE_CAP; i++) {
        t->keys[i] = -1;
    }
}

static void table_clear(Table *t) {
    for (int i = 0; i < t->used_len; i++) {
        t->keys[t->used[i]] = -1;
        t->counts[t->used[i]] = 0;
    }
    t->used_len = 0;
}

static void table_add(Table *t, i64 key) {
    uint64_t h = (uint64_t)key
        * 11400714819323198485ULL;
    size_t idx = (size_t)(h >> 45)
        & (TABLE_CAP - 1);
    while (t->keys[idx] != -1
            && t->keys[idx] != key) {
        idx = (idx + 1) & (TABLE_CAP - 1);
    }
    if (t->keys[idx] == -1) {
        t->keys[idx] = key;
        t->used[t->used_len++] = (int)idx;
    }
    t->counts[idx] += 1;
}

static i64 table_pairs(Table *t) {
    i64 total = 0;
    for (int i = 0; i < t->used_len; i++) {
        i64 c = t->counts[t->used[i]];
        total += c * (c - 1) / 2;
    }
    return total;
}

static i64 gcd_abs(i64 a, i64 b) {
    i64 x = a < 0 ? -a : a;
    i64 y = b < 0 ? -b : b;
    while (y != 0) {
        i64 r = x % y;
        x = y;
        y = r;
    }
    return x;
}

static i64 trapezoids_ii(const i64 *points,
        i64 n, Table *by_dir, Table *by_line,
        Table *by_mid, Table *by_mid_dir) {
    table_clear(by_dir);
    table_clear(by_line);
    table_clear(by_mid);
    table_clear(by_mid_dir);
    for (i64 i = 0; i < n; i++) {
        for (i64 j = i + 1; j < n; j++) {
            i64 x1 = points[2 * i];
            i64 y1 = points[2 * i + 1];
            i64 x2 = points[2 * j];
            i64 y2 = points[2 * j + 1];
            i64 dx = x2 - x1;
            i64 dy = y2 - y1;
            if (dx == 0 && dy == 0) {
                return 0;
            }
            i64 g = gcd_abs(dx, dy);
            dx /= g;
            dy /= g;
            if (dx < 0
                    || (dx == 0 && dy < 0)) {
                dx = -dx;
                dy = -dy;
            }
            i64 c = dy * x1 - dx * y1;
            i64 dir_key = (dx + 2000) * 4001
                + (dy + 2000);
            i64 line_key = dir_key * 8000001LL
                + (c + 4000000);
            i64 mid_key = (x1 + x2 + 2000)
                * 4001 + (y1 + y2 + 2000);
            i64 mid_dir_key = mid_key
                * 16008001LL + dir_key;
            table_add(by_dir, dir_key);
            table_add(by_line, line_key);
            table_add(by_mid, mid_key);
            table_add(by_mid_dir, mid_dir_key);
        }
    }
    return table_pairs(by_dir)
        - table_pairs(by_line)
        - table_pairs(by_mid)
        + table_pairs(by_mid_dir);
}

int main(void) {
    i64 *points = malloc(1000 * sizeof(i64));
    Table by_dir, by_line, by_mid, by_mid_dir;
    table_init(&by_dir);
    table_init(&by_line);
    table_init(&by_mid);
    table_init(&by_mid_dir);
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        i64 at = 0;
        for (i64 i = 0; i < 20; i++) {
            for (i64 j = 0; j < 25; j++) {
                points[2 * at] = j;
                points[2 * at + 1] = i;
                at += 1;
            }
        }
        check = (check * 131
            + trapezoids_ii(points, 500,
                &by_dir, &by_line, &by_mid,
                &by_mid_dir)) % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(points);
    return 0;
}

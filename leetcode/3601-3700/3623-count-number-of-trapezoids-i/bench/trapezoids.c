/*
 * Bench for LeetCode #3623: the
 * star arm on 20 queries, each
 * 100000 points (the constraint
 * ceiling) generated in the loop
 * from the LCG seeded 3623 --
 * state = (state * 1103515245 +
 * 12345) % 2147483648, draw =
 * state / 65536 -- continuing
 * across queries. Point i is
 * [i - 50000, draw % 4096 -
 * 2048], one draw per point, so
 * x keeps points distinct and
 * about 24 points share each of
 * the 4096 y levels. Generation
 * is inside the timed region for
 * every implementation. The sink
 * folds every answer as check =
 * (check * 131 + got) %
 * 1000000007 and prints "20
 * cases: checksum N".
 *
 * C has no hash map, so the level
 * counts live in a small
 * open-addressing table (linear
 * probing, capacity 16384, at
 * most 4096 levels in this
 * workload); the counting and
 * combining are the star arm's.
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;

#define TABLE_CAP 16384

typedef struct {
    i64 key;
    i64 count;
    int used;
} Slot;

static i64 trapezoids(const i64 *points, i64 n,
        Slot *table) {
    memset(table, 0,
        TABLE_CAP * sizeof(Slot));
    for (i64 i = 0; i < n; i++) {
        i64 y = points[2 * i + 1];
        uint64_t h = (uint64_t)(y + 2048)
            * 11400714819323198485ULL;
        size_t idx = (size_t)(h >> 50)
            & (TABLE_CAP - 1);
        while (table[idx].used
                && table[idx].key != y) {
            idx = (idx + 1) & (TABLE_CAP - 1);
        }
        table[idx].used = 1;
        table[idx].key = y;
        table[idx].count += 1;
    }
    i64 ans = 0;
    i64 prev = 0;
    for (i64 i = 0; i < TABLE_CAP; i++) {
        if (!table[i].used) {
            continue;
        }
        i64 c = table[i].count;
        i64 pairs = (c * (c - 1) / 2)
            % 1000000007LL;
        ans = (ans + pairs * prev)
            % 1000000007LL;
        prev = (prev + pairs)
            % 1000000007LL;
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 *points =
        malloc(200000 * sizeof(i64));
    Slot *table =
        malloc(TABLE_CAP * sizeof(Slot));
    i64 state = 3623;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        for (i64 i = 0; i < 100000; i++) {
            i64 r = next_random(&state);
            points[2 * i] = i - 50000;
            points[2 * i + 1] =
                r % 4096 - 2048;
        }
        check = (check * 131
            + trapezoids(points, 100000,
                table)) % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(points);
    free(table);
    return 0;
}

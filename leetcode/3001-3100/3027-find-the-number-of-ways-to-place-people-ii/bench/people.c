// LeetCode #3027: Find the Number of Ways to Place People II -- the
// bench twin of people.kara: the points sorted by x rising and y
// falling, and walking on from each A, a point no higher than A counted
// when it stands above every such point already passed.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t x, y;
} Point;

static int cmp(const void *pa, const void *pb) {
    const Point *a = pa, *b = pb;
    if (a->x != b->x)
        return (a->x > b->x) - (a->x < b->x);
    return (b->y > a->y) - (b->y < a->y);
}

static int64_t number_of_pairs(const Point *points, int64_t n) {
    Point *sorted = malloc(n * sizeof(Point));
    memcpy(sorted, points, n * sizeof(Point));
    qsort(sorted, n, sizeof(Point), cmp);
    int64_t pairs = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t top = sorted[i].y, highest = INT64_MIN;
        for (int64_t j = i + 1; j < n; j++) {
            int64_t y = sorted[j].y;
            if (y <= top && y > highest) {
                pairs++;
                highest = y;
            }
        }
    }
    free(sorted);
    return pairs;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 20, n = 1000, rounds = 5;
    int64_t seed = 3027;
    Point *cases = malloc(count * n * sizeof(Point));
    for (int64_t c = 0; c < count; c++) {
        Point *points = cases + c * n;
        int64_t have = 0;
        while (have < n) {
            int64_t hi = next_random(&seed), lo = next_random(&seed);
            int64_t x = (hi << 15 | lo) % 2000000001 - 1000000000;
            hi = next_random(&seed);
            lo = next_random(&seed);
            int64_t y = (hi << 15 | lo) % 2000000001 - 1000000000;
            int seen = 0;
            for (int64_t i = 0; i < have && !seen; i++)
                seen = points[i].x == x && points[i].y == y;
            if (!seen)
                points[have++] = (Point){x, y};
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + number_of_pairs(cases + c * n, n) + round) % 1000000007;
    printf("%lld sets of %lld points, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

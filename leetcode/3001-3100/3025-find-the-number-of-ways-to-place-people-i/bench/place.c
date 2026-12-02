// LeetCode #3025: Find the Number of Ways to Place People I -- the
// bench twin of place.kara: the points sorted by x rising and y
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
        int64_t top = sorted[i].y, highest = -1;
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
    const int64_t count = 20000, n = 50, rounds = 5;
    int64_t seed = 3025;
    Point *cases = malloc(count * n * sizeof(Point));
    for (int64_t c = 0; c < count; c++) {
        char seen[51 * 51] = {0};
        int64_t have = 0;
        while (have < n) {
            int64_t x = next_random(&seed) % 51;
            int64_t y = next_random(&seed) % 51;
            if (!seen[x * 51 + y]) {
                seen[x * 51 + y] = 1;
                cases[c * n + have++] = (Point){x, y};
            }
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

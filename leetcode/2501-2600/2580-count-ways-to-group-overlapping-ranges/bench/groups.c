/* LeetCode #2580: Count Ways to Group Overlapping Ranges -- the ★ arm's
 * sweep over the ranges sorted by start, benched; mirrors groups.kara.
 * Each call sorts a fresh copy with qsort, (start, end) ordered as the
 * tuples are. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define COUNT 20
#define N 50000

typedef struct { int64_t start, end; } Range;

static int cmp(const void *a, const void *b) {
    const Range *x = a, *y = b;
    if (x->start != y->start) return (x->start > y->start) - (x->start < y->start);
    return (x->end > y->end) - (x->end < y->end);
}

static int64_t count_ways(const Range *ranges, int n) {
    Range *sorted = malloc(sizeof(Range) * n);
    memcpy(sorted, ranges, sizeof(Range) * n);
    qsort(sorted, n, sizeof(Range), cmp);
    int64_t ways = 1, reach = -1;
    for (int i = 0; i < n; i++) {
        if (sorted[i].start > reach) ways = ways * 2 % MOD;
        if (sorted[i].end > reach) reach = sorted[i].end;
    }
    free(sorted);
    return ways;
}

static int64_t seed = 2580;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static Range draw(void) {
    int64_t hi = next_random();
    int64_t start = (hi * 32768 + next_random()) % 1000000000;
    int64_t end = start + next_random() * 32768 % 20000;
    return (Range){start, end < 1000000000 ? end : 1000000000};
}

int main(void) {
    static Range sets[COUNT][N];
    for (int s = 0; s < COUNT; s++)
        for (int i = 0; i < N; i++) sets[s][i] = draw();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int s = 0; s < COUNT; s++) {
            int64_t at = next_random() % N;
            sets[s][at] = draw();
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++)
            check = (check * 31 + count_ways(sets[(start + i) % COUNT], N) + pass) % 1000000007;
    }
    printf("10 passes over 20 sets of 50000 ranges: checksum %lld\n", (long long)check);
    return 0;
}

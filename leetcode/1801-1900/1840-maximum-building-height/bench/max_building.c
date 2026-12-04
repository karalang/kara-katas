// LeetCode #1840: Maximum Building Height -- the bench in C: the ★ arm over
// 100 calls on the first 50000 to 99999 of one list of 10^5 restrictions on
// 10^9 buildings, built once out of order, with limits up to 10^9, each
// run's length drawn from the checksum so far. Each call copies its run, a
// list of two-number lists, as the arm takes its list by value.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t id, height; } Limit;

static int by_building(const void *a, const void *b) {
    const Limit *x = a, *y = b;
    if (x->id != y->id) return x->id < y->id ? -1 : 1;
    return (x->height > y->height) - (x->height < y->height);
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t max_building(int64_t n, int64_t **restrictions, int64_t count) {
    Limit *limits = malloc((count + 1) * sizeof *limits);
    for (int64_t i = 0; i < count; i++) limits[i] = (Limit){restrictions[i][0], restrictions[i][1]};
    limits[count] = (Limit){1, 0};
    int64_t m = count + 1;
    qsort(limits, m, sizeof *limits, by_building);
    for (int64_t i = 1; i < m; i++)
        limits[i].height = min64(limits[i].height, limits[i - 1].height + limits[i].id - limits[i - 1].id);
    for (int64_t i = m - 2; i >= 0; i--)
        limits[i].height = min64(limits[i].height, limits[i + 1].height + limits[i + 1].id - limits[i].id);
    int64_t best = 0;
    for (int64_t i = 1; i < m; i++) {
        int64_t low = limits[i - 1].height, high = limits[i].height;
        int64_t gap = limits[i].id - limits[i - 1].id;
        int64_t diff = low > high ? low - high : high - low;
        best = max64(best, max64(low, high) + (gap - diff) / 2);
    }
    best = max64(best, limits[m - 1].height + n - limits[m - 1].id);
    free(limits);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1840;
    int64_t **base = malloc(100000 * sizeof *base);
    for (int64_t k = 0; k < 100000; k++) {
        int64_t slot = k * 7919 % 100000;
        base[k] = malloc(2 * sizeof **base);
        base[k][0] = 2 + slot * 9999 + next_random(&seed) % 9999;
        int64_t hi = next_random(&seed);
        base[k][1] = (hi * 32768 + next_random(&seed)) % 1000000001;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        int64_t n = 50000 + (check + call) % 50000;
        int64_t **run = malloc(n * sizeof *run);
        for (int64_t k = 0; k < n; k++) {
            run[k] = malloc(2 * sizeof **run);
            run[k][0] = base[k][0];
            run[k][1] = base[k][1];
        }
        check = (check * 31 + max_building(1000000000, run, n)) % 1000000007;
        for (int64_t k = 0; k < n; k++) free(run[k]);
        free(run);
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #2943: Maximize Area of Square Hole in Grid -- C mirror of
// hole.kara (★): each bar list copied and sorted, the longest run found in
// one scan, the side the shorter run plus one.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t longest_gap(const int64_t *bars, int64_t len) {
    int64_t *sorted = malloc(sizeof(int64_t) * len);
    memcpy(sorted, bars, sizeof(int64_t) * len);
    qsort(sorted, len, sizeof(int64_t), cmp);
    int64_t best = 1, run = 1;
    for (int64_t i = 1; i < len; i++) {
        if (sorted[i] == sorted[i - 1] + 1) run++;
        else run = 1;
        if (run > best) best = run;
    }
    free(sorted);
    return best + 1;
}

static int64_t maximize_square_hole_area(int64_t n, int64_t m, const int64_t *h, int64_t hl, const int64_t *v, int64_t vl) {
    (void)n; (void)m;
    int64_t a = longest_gap(h, hl), b = longest_gap(v, vl);
    int64_t side = a < b ? a : b;
    return side * side;
}

static int64_t seed = 2943;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void random_bars(int64_t *bars) {
    int64_t x = 2;
    for (int i = 0; i < 100; i++) {
        bars[i] = x;
        x += 1 + next_random() % 2;
    }
    for (int64_t i = 99; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t t = bars[i]; bars[i] = bars[j]; bars[j] = t;
    }
}

int main(void) {
    const int64_t count = 20000, rounds = 20, n = 1000000000;
    int64_t *h = malloc(sizeof(int64_t) * 100 * count);
    int64_t *v = malloc(sizeof(int64_t) * 100 * count);
    for (int64_t c = 0; c < count; c++) {
        random_bars(h + 100 * c);
        random_bars(v + 100 * c);
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + maximize_square_hole_area(n, n, h + 100 * c, 100, v + 100 * c, 100) + round) % 1000000007;
    printf("%lld grids of 100 bars each way, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(h); free(v);
    return 0;
}

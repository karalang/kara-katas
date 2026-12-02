// LeetCode #3017: Count the Number of Houses at a Certain Distance II --
// the bench twin of houses.kara: the street as a cycle of the houses x to
// y with a tail off each end, and from each house a few runs of
// distances added at once to a difference array.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void add(int64_t *diff, int64_t lo, int64_t hi, int64_t times) {
    if (lo <= hi) {
        diff[lo] += times;
        diff[hi + 1] -= times;
    }
}

static void cycle_from(int64_t *diff, int64_t p, int64_t l) {
    // the l houses of the cycle, seen from p streets before one of them
    if (p > 0) add(diff, p, p, 1);
    add(diff, p + 1, p + (l - 1) / 2, 2);
    if (l % 2 == 0) add(diff, p + l / 2, p + l / 2, 1);
}

static int64_t imin(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t imax(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t *count_of_pairs(int64_t n, int64_t x0, int64_t y0) {
    int64_t x = imin(x0, y0), y = imax(x0, y0);
    int64_t l = y - x + 1, a = x - 1, b = n - y, chord = imin(y - x, 1);
    int64_t *diff = calloc(n + 2, sizeof(int64_t));
    for (int64_t i = 1; i <= n; i++) {
        if (i < x) {
            int64_t p = x - i;
            add(diff, 1, i - 1, 1);
            add(diff, 1, p - 1, 1);
            cycle_from(diff, p, l);
            add(diff, p + chord + 1, p + chord + b, 1);
        } else if (i > y) {
            int64_t p = i - y;
            add(diff, 1, n - i, 1);
            add(diff, 1, p - 1, 1);
            cycle_from(diff, p, l);
            add(diff, p + chord + 1, p + chord + a, 1);
        } else {
            cycle_from(diff, 0, l);
            int64_t to_x = imin(i - x, l - (i - x));
            int64_t to_y = imin(y - i, l - (y - i));
            add(diff, to_x + 1, to_x + a, 1);
            add(diff, to_y + 1, to_y + b, 1);
        }
    }
    int64_t *result = malloc(n * sizeof(int64_t));
    int64_t run = 0;
    for (int64_t k = 1; k <= n; k++) {
        run += diff[k];
        result[k - 1] = run;
    }
    free(diff);
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 20, n = 100000, rounds = 3;
    int64_t seed = 3017;
    int64_t xs[20], ys[20];
    for (int64_t c = 0; c < count; c++) {
        xs[c] = 1 + next_random(&seed) % n;
        ys[c] = 1 + next_random(&seed) % n;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t *r = count_of_pairs(n, xs[c], ys[c]);
            for (int64_t k = 0; k < n; k++) check = (check * 31 + r[k] + round) % 1000000007;
            free(r);
        }
    }
    printf("%lld streets of %lld houses, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    return 0;
}

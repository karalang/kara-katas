// LeetCode #3015: Count the Number of Houses at a Certain Distance I --
// the bench twin of houses.kara: every pair i < j, the shortest way
// along the street or across the extra street either way, counted twice.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t iabs(int64_t v) { return v < 0 ? -v : v; }
static int64_t imin(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t *count_of_pairs(int64_t n, int64_t x, int64_t y) {
    int64_t *result = calloc(n, sizeof(int64_t));
    for (int64_t i = 1; i <= n; i++) {
        for (int64_t j = i + 1; j <= n; j++) {
            int64_t along = j - i;
            int64_t across = iabs(x - i) + 1 + iabs(y - j);
            int64_t back = iabs(y - i) + 1 + iabs(x - j);
            int64_t d = imin(imin(along, across), back);
            result[d - 1] += 2;
        }
    }
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 2000, n = 100, rounds = 5;
    int64_t seed = 3015;
    int64_t *xs = malloc(count * sizeof(int64_t)), *ys = malloc(count * sizeof(int64_t));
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
    free(xs);
    free(ys);
    return 0;
}

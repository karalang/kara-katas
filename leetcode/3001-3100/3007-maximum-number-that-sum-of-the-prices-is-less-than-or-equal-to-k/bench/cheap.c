// LeetCode #3007: Maximum Number That Sum of the Prices Is Less Than or
// Equal to K -- the bench twin of cheap.kara: the prices of 1 to n summed
// bit by bit, and a binary search for the largest n within k.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3007;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t accumulated(int64_t n, int64_t x) {
    int64_t total = 0;
    for (int64_t j = x - 1; j < 60 && ((int64_t)1 << j) <= n; j += x) {
        int64_t cycle = (int64_t)1 << (j + 1);
        int64_t half = (int64_t)1 << j;
        int64_t rest = (n + 1) % cycle - half;
        total += (n + 1) / cycle * half + (rest > 0 ? rest : 0);
    }
    return total;
}

static int64_t find_maximum_number(int64_t k, int64_t x) {
    int64_t lo = 0, hi = (int64_t)1 << 56;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo + 1) / 2;
        if (accumulated(mid, x) <= k) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    return lo;
}

int main(void) {
    const int64_t count = 50000, rounds = 2;
    int64_t *ks = malloc(sizeof *ks * count);
    int64_t *xs = malloc(sizeof *xs * count);
    for (int64_t c = 0; c < count; c++) {
        int64_t k = 0;
        for (int d = 0; d < 15; d++) {
            k = k * 10 + next_random() % 10;
        }
        ks[c] = k > 1 ? k : 1;
        xs[c] = 1 + next_random() % 8;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + find_maximum_number(ks[c], xs[c]) % 1000000007 + round) % 1000000007;
        }
    }
    printf("%lld cases of 15 digits, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(ks);
    free(xs);
    return 0;
}

// LeetCode #3021: Alice and Bob Playing Flower Game -- the bench twin of
// flowers.kara: half the n * m pairs, rounded down, have an odd sum.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t flower_game(int64_t n, int64_t m) { return n * m / 2; }

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 1000000, rounds = 10;
    int64_t seed = 3021;
    int64_t *ns = malloc(count * sizeof(int64_t)), *ms = malloc(count * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        ns[c] = 1 + next_random(&seed) % 100000;
        ms[c] = 1 + next_random(&seed) % 100000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + flower_game(ns[c], ms[c]) + round) % 1000000007;
    printf("%lld games, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(ns);
    free(ms);
    return 0;
}

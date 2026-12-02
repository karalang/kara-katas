// LeetCode #2939 bench -- mirror of xor.kara: shared low bits set in both
// factors, each differing bit, highest first, given to the factor
// smaller on the bits above.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static int64_t maximum_xor_product(int64_t a, int64_t b, int64_t n) {
    int64_t x = 0;
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t bit = (int64_t)1 << i;
        int64_t above_a = (a ^ x) >> (i + 1);
        int64_t above_b = (b ^ x) >> (i + 1);
        if ((a & bit) == (b & bit)) {
            if ((a & bit) == 0) x |= bit;
        } else if (above_a <= above_b) {
            if ((a & bit) == 0) x |= bit;
        } else if ((b & bit) == 0) {
            x |= bit;
        }
    }
    return ((a ^ x) % MOD) * ((b ^ x) % MOD) % MOD;
}

static int64_t seed = 2939;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t random_below(int64_t bits) {
    int64_t x = 0;
    for (int i = 0; i < 4; i++) x = x * 32768 + next_random();
    return x % ((int64_t)1 << bits);
}

int main(void) {
    int count = 100000, rounds = 5;
    int64_t *cases = malloc(sizeof(int64_t) * 3 * count);
    for (int c = 0; c < count; c++) {
        cases[3 * c] = random_below(50);
        cases[3 * c + 1] = random_below(50);
        cases[3 * c + 2] = 40 + next_random() % 11;
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + maximum_xor_product(cases[3 * c], cases[3 * c + 1], cases[3 * c + 2]) + round) % MOD;
    printf("%d triples, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(cases);
    return 0;
}

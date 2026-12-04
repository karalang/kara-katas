// LeetCode #3307 -- the bench, in C, the same as character.kara: bit i of
// k - 1 set means the k-th character lies in the half added by operation
// i, which moved it on one letter if that operation was a 1.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static char kth_character(int64_t k, const int64_t *operations) {
    int64_t rest = k - 1;
    int64_t shifts = 0;
    int64_t i = 0;
    while (rest > 0) {
        if ((rest & 1) == 1 && operations[i] == 1) {
            shifts++;
        }
        rest >>= 1;
        i++;
    }
    return (char)('a' + shifts % 26);
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 3600 games of 100 operations, the constraints' most, each asked for
    // 200 values of k up to 10^14, all drawn before any is answered
    seed = 3307;
    int64_t *operations = malloc(3600 * 100 * sizeof(int64_t));
    int64_t *ks = malloc(3600 * 200 * sizeof(int64_t));
    for (int g = 0; g < 3600; g++) {
        for (int i = 0; i < 100; i++) {
            operations[g * 100 + i] = next_random() % 2;
        }
        for (int q = 0; q < 200; q++) {
            int64_t a = next_random();
            int64_t b = next_random();
            int64_t c = next_random();
            ks[g * 200 + q] = 1 + ((a * 32768 + b) * 32768 + c) * 3 % 100000000000000LL;
        }
    }
    int64_t check = 0;
    for (int g = 0; g < 3600; g++) {
        for (int q = 0; q < 200; q++) {
            check = (check * 31 + kth_character(ks[g * 200 + q], operations + g * 100)) % 1000000007;
        }
    }
    printf("3600 games of 200 questions: checksum %lld\n", (long long)check);
    free(operations);
    free(ks);
    return 0;
}

// LeetCode #2997: Minimum Number of Operations to Make Array XOR Equal
// to K -- the bench twin of flips.kara: the XOR folded with k, and each
// bit still set one flip.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 100
#define N 100000
#define ROUNDS 10

static int64_t min_operations(const int64_t *nums, int n, int64_t k) {
    int64_t x = k;
    for (int i = 0; i < n; i++) x ^= nums[i];
    return __builtin_popcountll(x);
}

static int64_t seed = 2997;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            cases[(int64_t)c * N + i] = (hi * 32768 + next_random()) % 1000001;
        }
        int64_t hi = next_random();
        ks[c] = (hi * 32768 + next_random()) % 1000001;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + min_operations(cases + (int64_t)c * N, N, ks[c]) + round) % 1000000007;
        }
    }
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}

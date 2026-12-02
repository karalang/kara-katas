// LeetCode #3065 -- the bench twin of ops.kara in C.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t min_operations(const int64_t *nums, int64_t n, int64_t k) {
    int64_t ops = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] < k) {
            ops++;
        }
    }
    return ops;
}

static int64_t seed = 3065;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 20000, size = 50, rounds = 20;
    int64_t *cases = malloc(sizeof *cases * count * size);
    int64_t *ks = malloc(sizeof *ks * count);
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < size; i++) {
            int64_t hi = next_random();
            cases[c * size + i] = 1 + (hi * 32768 + next_random()) % 1000000;
        }
        ks[c] = 1 + next_random() % 980000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t ops = min_operations(cases + c * size, size, ks[c] + round * 1000);
            check = (check * 31 + ops + round) % 1000000007;
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(cases);
    free(ks);
    return 0;
}

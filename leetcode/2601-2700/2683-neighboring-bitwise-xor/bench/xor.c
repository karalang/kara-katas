// LeetCode #2683: Neighboring Bitwise XOR -- benchmark. The ★ arm's test:
// the derived values XORed together, an original existing when that is
// 0. The same workload as xor.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static bool does_valid_array_exist(const int64_t *derived, int64_t n) {
    int64_t x = 0;
    for (int64_t i = 0; i < n; i++) {
        x ^= derived[i];
    }
    return x == 0;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 1000000;
    int64_t seed = 2683;
    int64_t *derived = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        derived[i] = next_random(&seed) % 2;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 500; pass++) {
        int64_t flips = next_random(&seed) % 1000 + 1;
        for (int64_t j = 0; j < flips; j++) {
            int64_t i = place(&seed, n);
            derived[i] = 1 - derived[i];
        }
        bool a = does_valid_array_exist(derived, n);
        check = (check * 1009 + (a ? 2 : 1) + pass) % 1000000007;
    }
    printf("500 passes over 1000000 values: checksum %lld\n", (long long)check);
    free(derived);
    return 0;
}

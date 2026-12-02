// LeetCode #3125 bench -- the ★ arm: the highest power of two in n, read
// off its leading zeros, less one.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_number(int64_t n) {
    int64_t top = (int64_t)1 << (63 - __builtin_clzll((unsigned long long)n));
    return top - 1;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 2000000, seed = 3125;
    int64_t *numbers = malloc(sizeof(int64_t) * (size_t)count);
    for (int64_t i = 0; i < count; i++) {
        int64_t wide = next_random(&seed) << 45;
        wide += next_random(&seed) << 30;
        wide += next_random(&seed) << 15;
        wide += next_random(&seed);
        numbers[i] = 1 + (wide >> (next_random(&seed) % 60));
    }
    int64_t check = 0;
    for (int r = 0; r < 5; r++)
        for (int64_t i = 0; i < count; i++) check = (check * 31 + max_number(numbers[i]) % 1000000007) % 1000000007;
    printf("%lld numbers, 5 rounds: checksum %lld\n", (long long)count, (long long)check);
    free(numbers);
    return 0;
}

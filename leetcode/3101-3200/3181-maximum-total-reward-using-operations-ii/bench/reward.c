// Mirror of reward.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long max_total_reward(const long long *given, long long n) {
    long long *values = malloc(sizeof(long long) * n);
    memcpy(values, given, sizeof(long long) * n);
    qsort(values, n, sizeof(long long), cmp_ll);
    long long m = 0;
    for (long long i = 0; i < n; i++) {
        if (m == 0 || values[i] != values[m - 1]) values[m++] = values[i];
    }
    long long largest = values[m - 1];
    long long words = (2 * largest + 63) / 64;
    uint64_t *bits = calloc(words + 1, sizeof(uint64_t));
    bits[0] = 1;
    for (long long i = 0; i < m; i++) {
        long long v = values[i];
        long long shift = v % 64;
        for (long long w = (v + 63) / 64 - 1; w >= 0; w--) {
            uint64_t word = bits[w];
            long long top = v - 64 * w;
            if (top < 64) word &= ((uint64_t)1 << top) - 1;
            long long to = w + v / 64;
            bits[to] |= word << shift;
            if (shift > 0) bits[to + 1] |= word >> (64 - shift);
        }
    }
    long long w = words;
    while (bits[w] == 0) w--;
    long long best = 64 * w + 63 - __builtin_clzll(bits[w]);
    free(values);
    free(bits);
    return best;
}

int main(void) {
    long long seed = 3181;
    static long long arrays[2][50000];
    for (int a = 0; a < 2; a++) {
        for (int i = 0; i < 50000; i++) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            arrays[a][i] = 1 + r % 50000;
        }
    }
    long long total = 0, check = 0;
    for (int a = 0; a < 2; a++) {
        long long reward = max_total_reward(arrays[a], 50000);
        total += reward;
        check = (check * 31 + reward) % 1000000007;
    }
    printf("2 arrays of 50000 values: reward sum %lld, checksum %lld\n", total, check);
    return 0;
}

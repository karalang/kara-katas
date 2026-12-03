// Mirror of triplets.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100
#define T 2000

static int64_t seed = 3199;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void split(const int64_t *values, int64_t n, int64_t *even, int64_t *odd) {
    int64_t o = 0;
    for (int64_t i = 0; i < n; i++)
        if (__builtin_popcountll((uint64_t)values[i]) % 2 == 1) o++;
    *even = n - o;
    *odd = o;
}

static int64_t triplet_count(const int64_t *a, const int64_t *b, const int64_t *c, int64_t n) {
    int64_t a_even, a_odd, b_even, b_odd, c_even, c_odd;
    split(a, n, &a_even, &a_odd);
    split(b, n, &b_even, &b_odd);
    split(c, n, &c_even, &c_odd);
    return a_even * b_even * c_even + a_even * b_odd * c_odd + a_odd * b_even * c_odd + a_odd * b_odd * c_even;
}

int main(void) {
    int64_t *values = malloc(sizeof(int64_t) * T * 3 * N);
    for (int t = 0; t < T; t++)
        for (int k = 0; k < 3; k++)
            for (int i = 0; i < N; i++)
                values[(t * 3 + k) * N + i] = next_random() % 101;
    int64_t total = 0, check = 0;
    for (int round = 0; round < 60; round++) {
        for (int t = 0; t < T; t++) {
            int64_t *base = values + t * 3 * N;
            int64_t count = triplet_count(base, base + N, base + 2 * N, N);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("2000 triples of 100 values, 60 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(values);
    return 0;
}

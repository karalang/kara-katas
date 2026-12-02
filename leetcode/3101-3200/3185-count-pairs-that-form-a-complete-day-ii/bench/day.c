// Mirror of day.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long count_complete_day_pairs(const long long *hours, long long n) {
    long long seen[24] = {0};
    long long pairs = 0;
    for (long long i = 0; i < n; i++) {
        long long r = hours[i] % 24;
        pairs += seen[(24 - r) % 24];
        seen[r]++;
    }
    return pairs;
}

int main(void) {
    enum { A = 3, N = 500000 };
    long long seed = 3185;
    long long *arrays = malloc(sizeof(long long) * A * N);
    for (long long a = 0; a < A; a++) {
        for (long long i = 0; i < N; i++) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            arrays[a * N + i] = 1 + r % 1000000000;
        }
    }
    long long total = 0, check = 0;
    for (int round = 0; round < 32; round++) {
        for (long long a = 0; a < A; a++) {
            long long pairs = count_complete_day_pairs(arrays + a * N, N);
            total += pairs;
            check = (check * 31 + pairs) % 1000000007;
        }
    }
    printf("3 arrays of 500000 hours, 32 rounds: pair sum %lld, checksum %lld\n", total, check);
    free(arrays);
    return 0;
}

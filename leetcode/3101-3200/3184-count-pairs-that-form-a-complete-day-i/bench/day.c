// Mirror of day.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long count_complete_day_pairs(const long long *hours, int n) {
    long long pairs = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if ((hours[i] + hours[j]) % 24 == 0) pairs++;
        }
    }
    return pairs;
}

int main(void) {
    enum { A = 15000, N = 100 };
    long long seed = 3184;
    long long *arrays = malloc(sizeof(long long) * A * N);
    for (long long a = 0; a < A; a++) {
        for (int i = 0; i < N; i++) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            arrays[a * N + i] = 1 + r % 1000000000;
        }
    }
    long long total = 0, check = 0;
    for (long long a = 0; a < A; a++) {
        long long pairs = count_complete_day_pairs(arrays + a * N, N);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    printf("15000 arrays of 100 hours: pair sum %lld, checksum %lld\n", total, check);
    free(arrays);
    return 0;
}

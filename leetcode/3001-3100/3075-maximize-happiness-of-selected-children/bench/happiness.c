// LeetCode #3075 bench -- the ★ arm: the happiest k, chosen happiest
// first, each worth its happiness less its turn and never below 0.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int desc(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x < y) - (x > y);
}

static long long maximum_happiness_sum(const long long *happiness, int n, long long k, long long *sorted) {
    memcpy(sorted, happiness, sizeof(long long) * n);
    qsort(sorted, n, sizeof(long long), desc);
    long long sum = 0;
    for (long long i = 0; i < k; i++) {
        long long worth = sorted[i] - i;
        sum += worth > 0 ? worth : 0;
    }
    return sum;
}

int main(void) {
    int count = 20, size = 200000, rounds = 4;
    long long seed = 3075;
    long long *values = malloc(sizeof(long long) * count * size);
    long long *ks = malloc(sizeof(long long) * count);
    long long *sorted = malloc(sizeof(long long) * size);
    for (int c = 0; c < count; c++) {
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            values[(long long)c * size + i] = 1 + (hi * 32768 + lo) % 100000000;
        }
        ks[c] = 1 + next_random(&seed) % size;
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + maximum_happiness_sum(values + (long long)c * size, size, ks[c], sorted) % 1000000007 + round) % 1000000007;
    printf("%d cases of %d children, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(values);
    free(ks);
    free(sorted);
    return 0;
}

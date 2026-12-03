// Mirror of average.kara (the ★ arm) and its bench.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3194;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int compare(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static double minimum_average(const int64_t *nums, int64_t n) {
    int64_t *sorted = malloc(n * sizeof(int64_t));
    memcpy(sorted, nums, n * sizeof(int64_t));
    qsort(sorted, n, sizeof(int64_t), compare);
    double least = INFINITY;
    for (int64_t i = 0; i < n / 2; i++) {
        double average = (double)(sorted[i] + sorted[n - 1 - i]) / 2.0;
        least = fmin(least, average);
    }
    free(sorted);
    return least;
}

int main(void) {
    static int64_t arrays[2000][50];
    for (int a = 0; a < 2000; a++)
        for (int i = 0; i < 50; i++) arrays[a][i] = 1 + next_random() % 50;
    double total = 0.0;
    int64_t check = 0;
    for (int round = 0; round < 500; round++) {
        for (int a = 0; a < 2000; a++) {
            double average = minimum_average(arrays[a], 50);
            total += average;
            check = (check * 31 + (int64_t)(2.0 * average)) % 1000000007;
        }
    }
    printf("2000 arrays of 50 values, 500 rounds: average sum %.1f, checksum %lld\n", total, (long long)check);
    return 0;
}

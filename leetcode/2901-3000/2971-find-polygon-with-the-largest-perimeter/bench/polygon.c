// LeetCode #2971: Find Polygon With the Largest Perimeter -- C mirror of
// polygon.kara (★): sorted rising, the numbers before each one summed;
// the last side they add up to more than gives the largest perimeter.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 2000, ROUNDS = 5, N = 1000 };

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t largest_perimeter(const int64_t *nums, int64_t n) {
    static int64_t sorted[N];
    memcpy(sorted, nums, sizeof(int64_t) * (size_t)n);
    qsort(sorted, (size_t)n, sizeof(int64_t), cmp);
    int64_t before = 0, best = -1;
    for (int64_t i = 0; i < n; i++) {
        if (before > sorted[i]) best = before + sorted[i];
        before += sorted[i];
    }
    return best;
}

static int64_t seed = 2971;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            cases[c][i] = 1 + (hi * 32768 + next_random()) % 1000000000;
        }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + largest_perimeter(cases[c], N) % 1000000007 + round) % 1000000007;
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

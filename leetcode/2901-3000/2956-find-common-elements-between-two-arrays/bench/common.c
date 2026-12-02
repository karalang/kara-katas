// LeetCode #2956: Find Common Elements Between Two Arrays -- C mirror of
// common.kara (★): each array made a set, and the other's numbers
// counted by membership. The numbers are 1 to 100, so a set is a
// 101-slot table of flags.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 100000, ROUNDS = 2, N = 100 };

static void find_intersection_values(const int64_t *a, const int64_t *b, int64_t n, int64_t m, int64_t out[2]) {
    bool in1[101], in2[101];
    memset(in1, 0, sizeof in1);
    memset(in2, 0, sizeof in2);
    for (int64_t i = 0; i < n; i++) in1[a[i]] = true;
    for (int64_t j = 0; j < m; j++) in2[b[j]] = true;
    out[0] = out[1] = 0;
    for (int64_t i = 0; i < n; i++) out[0] += in2[a[i]];
    for (int64_t j = 0; j < m; j++) out[1] += in1[b[j]];
}

static int64_t seed = 2956;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t *a = malloc((size_t)COUNT * N * sizeof *a);
    int64_t *b = malloc((size_t)COUNT * N * sizeof *b);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) a[(size_t)c * N + i] = 1 + next_random() % 100;
        for (int j = 0; j < N; j++) b[(size_t)c * N + j] = 1 + next_random() % 100;
    }
    int64_t check = 0, found[2];
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            find_intersection_values(a + (size_t)c * N, b + (size_t)c * N, N, N, found);
            check = ((check * 31 + found[0]) * 31 + found[1] + round) % 1000000007;
        }
    }
    printf("%d pairs of 100 numbers, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(a);
    free(b);
    return 0;
}

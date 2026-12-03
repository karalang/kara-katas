// Mirror of groups.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100
#define C 10000

static int64_t seed = 3206;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t number_of_alternating_groups(const int64_t *colors, int64_t n) {
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t left = colors[(i + n - 1) % n];
        int64_t right = colors[(i + 1) % n];
        if (colors[i] != left && colors[i] != right) count++;
    }
    return count;
}

int main(void) {
    int64_t *circles = malloc(sizeof(int64_t) * C * N);
    for (int t = 0; t < C; t++)
        for (int i = 0; i < N; i++) circles[t * N + i] = next_random() % 2;
    int64_t total = 0, check = 0;
    for (int round = 0; round < 40; round++) {
        for (int t = 0; t < C; t++) {
            int64_t count = number_of_alternating_groups(circles + t * N, N);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("10000 circles of 100 tiles, 40 rounds: group sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(circles);
    return 0;
}

// Mirror of groups.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t seed = 3208;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t number_of_alternating_groups(const int64_t *colors, int64_t n, int64_t k) {
    int64_t run = 1, count = 0;
    for (int64_t i = 1; i < n + k - 1; i++) {
        if (colors[i % n] != colors[(i - 1) % n]) run++;
        else run = 1;
        if (i >= k - 1 && run >= k) count++;
    }
    return count;
}

int main(void) {
    int64_t ks[10] = {3, 5, 10, 50, 100, 500, 1000, 5000, 50000, 100000};
    int64_t *circles[10];
    for (int t = 0; t < 10; t++) {
        circles[t] = malloc(N * sizeof(int64_t));
        circles[t][0] = next_random() % 2;
        for (int i = 1; i < N; i++) {
            int64_t last = circles[t][i - 1];
            circles[t][i] = next_random() % 20 == 0 ? last : 1 - last;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 30; round++) {
        for (int t = 0; t < 10; t++) {
            int64_t count = number_of_alternating_groups(circles[t], N, ks[t]);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("10 circles of 100000 tiles, 30 rounds: group sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 10; t++) free(circles[t]);
    return 0;
}

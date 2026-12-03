// Mirror of points.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t seed = 3207;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t maximum_points(const int64_t *enemies, int64_t n, int64_t current_energy) {
    int64_t weakest = enemies[0];
    for (int64_t i = 1; i < n; i++)
        if (enemies[i] < weakest) weakest = enemies[i];
    if (current_energy < weakest) return 0;
    int64_t sum = 0;
    for (int64_t i = 0; i < n; i++) sum += enemies[i];
    return (current_energy + sum - weakest) / weakest;
}

int main(void) {
    int64_t *enemies[20];
    int64_t energies[20];
    for (int t = 0; t < 20; t++) {
        enemies[t] = malloc(N * sizeof(int64_t));
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            enemies[t][i] = 1 + (hi * 32768 + lo) % 1000000000;
        }
        int64_t hi = next_random();
        int64_t lo = next_random();
        energies[t] = (hi * 32768 + lo) % 1000000001;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 100; round++) {
        for (int t = 0; t < 20; t++) {
            int64_t points = maximum_points(enemies[t], N, energies[t]);
            total += points;
            check = (check * 31 + points) % 1000000007;
        }
    }
    printf("20 cases of 100000 enemies, 100 rounds: point sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int t = 0; t < 20; t++) free(enemies[t]);
    return 0;
}

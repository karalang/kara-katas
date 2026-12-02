// LeetCode #2923: Find Champion I -- the bench's C mirror (see
// champion.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2923;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t find_champion(int64_t **grid, int64_t n) {
    for (int64_t i = 0; i < n; i++) {
        int64_t sum = 0;
        for (int64_t j = 0; j < n; j++) sum += grid[i][j];
        if (sum == n - 1) return i;
    }
    return -1;
}

int main(void) {
    enum { COUNT = 2000, ROUNDS = 50, N = 100 };
    int64_t ***cases = malloc(sizeof(int64_t **) * COUNT);
    int64_t strength[N];
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) strength[i] = i;
        for (int i = N - 1; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t t = strength[i];
            strength[i] = strength[j];
            strength[j] = t;
        }
        cases[c] = malloc(sizeof(int64_t *) * N);
        for (int i = 0; i < N; i++) {
            cases[c][i] = malloc(sizeof(int64_t) * N);
            for (int j = 0; j < N; j++) cases[c][i][j] = strength[i] > strength[j] ? 1 : 0;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) check = (check * 31 + find_champion(cases[c], N) + round) % 1000000007;
    printf("%d tournaments of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) free(cases[c][i]);
        free(cases[c]);
    }
    free(cases);
    return 0;
}

// LeetCode #3147 -- the ★ arm in C: the energy gained starting from i is
// energy[i] plus the energy gained starting from i + k, filled in one
// pass from the end, the largest kept.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t maximum_energy(const int64_t *energy, int64_t n, int64_t k) {
    int64_t *gained = malloc(sizeof(int64_t) * n);
    int64_t best = INT64_MIN;
    for (int64_t i = n - 1; i >= 0; i--) {
        gained[i] = energy[i] + (i + k < n ? gained[i + k] : 0);
        if (gained[i] > best) best = gained[i];
    }
    free(gained);
    return best;
}

static int64_t seed = 3147;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static const int64_t jumps[8] = {1, 2, 7, 64, 317, 1000, 50000, 99999};
    static int64_t dungeons[8][N];
    for (int d = 0; d < 8; d++)
        for (int i = 0; i < N; i++) dungeons[d][i] = next_random() % 2001 - 1000;
    int64_t check = 0;
    for (int r = 0; r < 40; r++)
        for (int d = 0; d < 8; d++)
            check = (check * 31 + maximum_energy(dungeons[d], N, jumps[d]) + 1000) % 1000000007;
    printf("8 dungeons of 100000 energies, 40 rounds: checksum %lld\n", (long long)check);
    return 0;
}

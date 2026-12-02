// LeetCode #2965: Find Missing and Repeated Values -- C mirror of
// values.kara (★): a count for every value from 1 to n^2; the repeated
// one is counted twice and the missing one never.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { COUNT = 2000, ROUNDS = 5, N = 50, M = N * N };

static void find_missing_and_repeated_values(const int64_t *grid, int64_t n, int64_t answer[2]) {
    static int64_t seen[M + 1];
    memset(seen, 0, sizeof(int64_t) * (size_t)(n * n + 1));
    for (int64_t r = 0; r < n; r++)
        for (int64_t c = 0; c < n; c++) seen[grid[r * n + c]]++;
    answer[0] = answer[1] = 0;
    for (int64_t v = 1; v <= n * n; v++) {
        if (seen[v] == 2) answer[0] = v;
        else if (seen[v] == 0) answer[1] = v;
    }
}

static int64_t seed = 2965;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t grids[COUNT][M];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        int64_t *values = grids[c];
        for (int64_t i = 0; i < M; i++) values[i] = i + 1;
        for (int64_t i = M - 1; i >= 1; i--) {
            int64_t j = next_random() % (i + 1), t = values[i];
            values[i] = values[j];
            values[j] = t;
        }
        int64_t gone = next_random() % M;
        int64_t twice = (gone + 1 + next_random() % (M - 1)) % M;
        values[gone] = values[twice];
    }
    int64_t check = 0, found[2];
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            find_missing_and_repeated_values(grids[c], N, found);
            check = (check * 31 + found[0] * 101 + found[1] + round) % 1000000007;
        }
    printf("%d grids of %d x %d, %d rounds: checksum %lld\n", COUNT, N, N, ROUNDS, (long long)check);
    return 0;
}

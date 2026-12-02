// LeetCode #2931: Maximum Spending After Buying Items -- the bench's C
// mirror (see spending.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 2931;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int cmp_up(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int cmp_down(const void *a, const void *b) { return cmp_up(b, a); }

// the grid as `m` rows of `n` values, laid out one row after another
static int64_t max_spending(const int64_t *values, int64_t m, int64_t n, int64_t *scratch) {
    memcpy(scratch, values, sizeof(int64_t) * m * n);
    qsort(scratch, (size_t)(m * n), sizeof(int64_t), cmp_up);
    int64_t total = 0;
    for (int64_t d = 0; d < m * n; d++) total += scratch[d] * (d + 1);
    return total;
}

int main(void) {
    enum { COUNT = 40, ROUNDS = 10, M = 10, N = 10000 };
    int64_t *grids = malloc(sizeof(int64_t) * COUNT * M * N);
    int64_t *scratch = malloc(sizeof(int64_t) * M * N);
    for (int c = 0; c < COUNT; c++)
        for (int r = 0; r < M; r++) {
            int64_t *row = grids + ((int64_t)c * M + r) * N;
            for (int i = 0; i < N; i++) {
                int64_t hi = next_random();
                row[i] = 1 + (hi * 32768 + next_random()) % 1000000;
            }
            qsort(row, N, sizeof(int64_t), cmp_down);
        }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_spending(grids + (int64_t)c * M * N, M, N, scratch) % 1000000007 + round) %
                    1000000007;
    printf("%d grids of 10 x 10000, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(grids);
    free(scratch);
    return 0;
}

// LeetCode #2906: Construct Product Matrix -- the bench's C mirror (see
// product.kara). Each grid is n rows of m cells, stored row by row.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 12345

static int64_t seed = 2906;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void construct_product_matrix(const int64_t *grid, int64_t n, int64_t m, int64_t *answer) {
    int64_t after = 1;
    for (int64_t i = n - 1; i >= 0; i--)
        for (int64_t j = m - 1; j >= 0; j--) {
            answer[i * m + j] = after;
            after = after * (grid[i * m + j] % MOD) % MOD;
        }
    int64_t before = 1;
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = 0; j < m; j++) {
            answer[i * m + j] = answer[i * m + j] * before % MOD;
            before = before * (grid[i * m + j] % MOD) % MOD;
        }
}

int main(void) {
    enum { COUNT = 60, ROUNDS = 5, CELLS = 100000 };
    static const int64_t shapes[6] = {1, 2, 10, 100, 1000, 100000};
    int64_t *grids = malloc(sizeof(int64_t) * COUNT * CELLS);
    int64_t *answer = malloc(sizeof(int64_t) * CELLS);
    for (int c = 0; c < COUNT; c++) {
        for (int k = 0; k < CELLS; k++) {
            int64_t a = next_random();
            int64_t x = 1 + 15 * ((a * 32768 + next_random()) % 66666666);
            grids[(int64_t)c * CELLS + k] = x % 823 == 0 ? x + 15 : x;
        }
        if (c % 2 == 1) grids[(int64_t)c * CELLS] *= 3;
    }
    int64_t zeros = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t n = shapes[c % 6];
            construct_product_matrix(grids + (int64_t)c * CELLS, n, CELLS / n, answer);
            for (int k = 0; k < CELLS; k++) {
                if (answer[k] == 0) zeros++;
                check = (check * 31 + answer[k] + round) % 1000000007;
            }
        }
    printf("%d grids of %d, %d rounds: %lld cells zero, checksum %lld\n", COUNT, CELLS, ROUNDS, (long long)zeros, (long long)check);
    free(grids);
    free(answer);
    return 0;
}

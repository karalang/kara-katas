// LeetCode #1975 bench: ten 250 x 250 matrices of values from -10^5 to
// 10^5 drawn once; then 400 calls of the ★ arm, each on the matrix the
// checksum so far picks.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 250

static int64_t max_matrix_sum(int64_t **matrix, int n) {
    // a flip of two neighbours moves a minus sign anywhere, two at a time,
    // so every minus can be cleared but one when their count is odd; that
    // one is left on the smallest magnitude
    int64_t total = 0, negatives = 0, smallest = INT64_MAX;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            int64_t x = matrix[r][c];
            int64_t a = x < 0 ? -x : x;
            total += a;
            if (x < 0) negatives++;
            if (a < smallest) smallest = a;
        }
    }
    return negatives % 2 == 0 ? total : total - 2 * smallest;
}

static int64_t seed = 1975;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t **matrices[10];
    for (int k = 0; k < 10; k++) {
        matrices[k] = malloc(N * sizeof(int64_t *));
        for (int r = 0; r < N; r++) {
            matrices[k][r] = malloc(N * sizeof(int64_t));
            for (int c = 0; c < N; c++) {
                int64_t a = next_random();
                int64_t b = next_random();
                matrices[k][r][c] = (a * 32768 + b) % 200001 - 100000;
            }
        }
    }
    int64_t check = 0;
    for (int i = 0; i < 400; i++) {
        check = (check * 31 + max_matrix_sum(matrices[check % 10], N)) % 1000000007;
    }
    printf("400 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 10; k++) {
        for (int r = 0; r < N; r++) free(matrices[k][r]);
        free(matrices[k]);
    }
    return 0;
}

// LeetCode #3033: Modify the Matrix -- the bench twin of modify.kara:
// each column's largest value found in one pass over the rows, then a
// copy of the matrix with every -1 replaced by its column's largest.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t *modified_matrix(const int64_t *matrix, int m, int n) {
    int64_t largest[64];
    for (int j = 0; j < n; j++)
        largest[j] = -1;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (matrix[i * n + j] > largest[j])
                largest[j] = matrix[i * n + j];
    int64_t *answer = malloc(sizeof(int64_t) * m * n);
    memcpy(answer, matrix, sizeof(int64_t) * m * n);
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (answer[i * n + j] == -1)
                answer[i * n + j] = largest[j];
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 2000, SIZE = 50 };
    const int64_t rounds = 10;
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * SIZE * SIZE);
    int64_t seed = 3033;
    for (int c = 0; c < COUNT * SIZE * SIZE; c++) {
        int64_t r = next_random(&seed) % 404;
        cases[c] = r < 101 ? -1 : r % 101;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t *answer = modified_matrix(cases + (size_t)c * SIZE * SIZE, SIZE, SIZE);
            int64_t total = 0;
            for (int k = 0; k < SIZE * SIZE; k++)
                total += answer[k];
            free(answer);
            check = (check * 31 + total + round) % 1000000007;
        }
    printf("%d matrices of %d by %d, %lld rounds: checksum %lld\n", COUNT, SIZE, SIZE, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

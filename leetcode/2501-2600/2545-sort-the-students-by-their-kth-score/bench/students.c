/* LeetCode #2545: Sort the Students by Their Kth Score -- the ★ arm's
 * sort by the kth score, highest first, benched; mirrors students.kara.
 * A matrix is copied into a scratch buffer and its row pointers sorted. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define COUNT 100
#define M 250
#define N 20

static int64_t seed = 2545;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t sort_k;
static int by_score(const void *a, const void *b) {
    int64_t x = (*(int64_t *const *)a)[sort_k], y = (*(int64_t *const *)b)[sort_k];
    return x < y ? 1 : x > y ? -1 : 0;
}

static void sort_the_students(int64_t **rows, int64_t m, int64_t k) {
    sort_k = k;
    qsort(rows, m, sizeof(int64_t *), by_score);
}

int main(void) {
    static int64_t matrices[COUNT][M][N];
    static int64_t values[M * N];
    static int64_t scratch[M][N];
    static int64_t *rows[M];
    for (int a = 0; a < COUNT; a++) {
        for (int i = 0; i < M * N; i++) values[i] = i + 1;
        for (int64_t i = M * N - 1; i >= 1; i--) {
            int64_t hi = next_random();
            int64_t j = (hi * 32768 + next_random()) % (i + 1);
            int64_t t = values[i]; values[i] = values[j]; values[j] = t;
        }
        for (int r = 0; r < M; r++)
            for (int c = 0; c < N; c++) matrices[a][r][c] = values[r * N + c] * 20;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int a = 0; a < COUNT; a++) {
            int64_t x = next_random() % M, y = next_random() % M;
            int64_t t[N];
            memcpy(t, matrices[a][x], sizeof t);
            memcpy(matrices[a][x], matrices[a][y], sizeof t);
            memcpy(matrices[a][y], t, sizeof t);
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++) {
            int64_t k = next_random() % N;
            memcpy(scratch, matrices[(start + i) % COUNT], sizeof scratch);
            for (int r = 0; r < M; r++) rows[r] = scratch[r];
            sort_the_students(rows, M, k);
            for (int r = 0; r < M; r++) check = (check * 31 + rows[r][0] * 7 + rows[r][k] + pass) % MOD;
        }
    }
    printf("200 passes over 100 matrices of 250 by 20: checksum %lld\n", (long long)check);
    return 0;
}

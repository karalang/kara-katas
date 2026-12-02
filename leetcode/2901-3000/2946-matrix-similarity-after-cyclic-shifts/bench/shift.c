// LeetCode #2946: Matrix Similarity After Cyclic Shifts -- C mirror of
// shift.kara (★): every cell compared with the cell `k` along from it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int are_similar(const int64_t *mat, int64_t m, int64_t n, int64_t k) {
    for (int64_t i = 0; i < m; i++) {
        const int64_t *row = mat + i * n;
        for (int64_t j = 0; j < n; j++)
            if (row[j] != row[(j + k) % n]) return 0;
    }
    return 1;
}

static int64_t seed = 2946;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 10000, rounds = 10;
    int64_t *mats = malloc(sizeof(int64_t) * 625 * count);
    int64_t *ks = malloc(sizeof(int64_t) * count);
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < 25; i++) {
            int64_t base[5];
            for (int b = 0; b < 5; b++) base[b] = 1 + next_random() % 25;
            for (int64_t j = 0; j < 25; j++) mats[c * 625 + i * 25 + j] = base[j % 5];
        }
        ks[c] = next_random() % 4 == 0 ? 1 + next_random() % 50 : 5 * (1 + next_random() % 10);
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + are_similar(mats + c * 625, 25, 25, ks[c]) + round) % 1000000007;
    printf("%lld matrices of 25 x 25, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(mats); free(ks);
    return 0;
}

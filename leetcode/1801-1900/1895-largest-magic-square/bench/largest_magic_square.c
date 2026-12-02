// LeetCode #1895: Largest Magic Square -- the bench in C: the same ★
// algorithm and workload as largest_magic_square.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define S 50
#define CASES 20

static int64_t grids[CASES][S][S];

static int64_t largest_magic_square(int64_t g[S][S], int64_t m, int64_t n) {
    int64_t *row = calloc((m + 1) * (n + 1), sizeof(int64_t));
    int64_t *col = calloc((m + 1) * (n + 1), sizeof(int64_t));
    int64_t *down = calloc((m + 1) * (n + 2), sizeof(int64_t));
    int64_t *up = calloc((m + 1) * (n + 2), sizeof(int64_t));
#define ROW(i, j) row[(i) * (n + 1) + (j)]
#define COL(i, j) col[(i) * (n + 1) + (j)]
#define DOWN(i, j) down[(i) * (n + 2) + (j)]
#define UP(i, j) up[(i) * (n + 2) + (j)]
    for (int64_t i = 0; i < m; i++) {
        for (int64_t j = 0; j < n; j++) {
            int64_t v = g[i][j];
            ROW(i + 1, j + 1) = ROW(i + 1, j) + v;
            COL(i + 1, j + 1) = COL(i, j + 1) + v;
            DOWN(i + 1, j + 1) = DOWN(i, j) + v;
            UP(i + 1, j + 1) = UP(i, j + 2) + v;
        }
    }
    int64_t answer = 1;
    for (int64_t k = m < n ? m : n; k > 1 && answer == 1; k--) {
        for (int64_t i = 0; i < m - k + 1 && answer == 1; i++) {
            for (int64_t j = 0; j < n - k + 1; j++) {
                int64_t target = DOWN(i + k, j + k) - DOWN(i, j);
                bool magic = UP(i + k, j + 1) - UP(i, j + k + 1) == target;
                for (int64_t d = 0; d < k && magic; d++) {
                    magic = ROW(i + d + 1, j + k) - ROW(i + d + 1, j) == target &&
                            COL(i + k, j + d + 1) - COL(i, j + d + 1) == target;
                }
                if (magic) {
                    answer = k;
                    break;
                }
            }
        }
    }
    free(row);
    free(col);
    free(down);
    free(up);
    return answer;
}

static int64_t seed = 1895;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < CASES; c++)
        for (int i = 0; i < S; i++)
            for (int j = 0; j < S; j++) grids[c][i][j] = 1 + next_random() % 2;
    int64_t check = 0;
    for (int64_t call = 0; call < 2000; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + largest_magic_square(grids[c], S, S)) % 1000000007;
    }
    printf("2000 calls: checksum %lld\n", (long long)check);
    return 0;
}

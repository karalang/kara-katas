// LeetCode #3000: Maximum Area of Longest Diagonal Rectangle -- the
// bench twin of diagonal.kara: the diagonals compared squared, the area
// breaking a tie, in one pass.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 20000
#define N 100
#define ROUNDS 50

static int64_t area_of_max_diagonal(int64_t (*d)[2], int n) {
    int64_t best_diagonal = 0, best_area = 0;
    for (int i = 0; i < n; i++) {
        int64_t diagonal = d[i][0] * d[i][0] + d[i][1] * d[i][1];
        int64_t area = d[i][0] * d[i][1];
        if (diagonal > best_diagonal || (diagonal == best_diagonal && area > best_area)) {
            best_diagonal = diagonal;
            best_area = area;
        }
    }
    return best_area;
}

static int64_t seed = 3000;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t (*cases)[2] = malloc(sizeof(int64_t[2]) * COUNT * N);
    for (int64_t i = 0; i < (int64_t)COUNT * N; i++) {
        int64_t a = 1 + next_random() % 100;
        cases[i][0] = a;
        cases[i][1] = 1 + next_random() % 100;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + area_of_max_diagonal(cases + (int64_t)c * N, N) + round) % 1000000007;
        }
    }
    printf("%d lists of %d rectangles, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}

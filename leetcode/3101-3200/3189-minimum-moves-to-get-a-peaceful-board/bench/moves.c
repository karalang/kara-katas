// Mirror of moves.kara (the ★ arm) and its bench. The cells taken while
// a board is drawn are marked in an array, C having no set.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BOARDS 200
#define N 500

static int64_t seed = 3189;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// the moves along one axis: the running surplus of rooks over lines
static int64_t spread(const int64_t *lines, int64_t n) {
    int64_t *count = calloc(n, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) count[lines[i]]++;
    int64_t surplus = 0, moves = 0;
    for (int64_t line = 0; line < n; line++) {
        surplus += count[line] - 1;
        moves += surplus < 0 ? -surplus : surplus;
    }
    free(count);
    return moves;
}

static int64_t min_moves(int64_t (*rooks)[2], int64_t n) {
    int64_t *rows = malloc(n * sizeof(int64_t));
    int64_t *columns = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        rows[i] = rooks[i][0];
        columns[i] = rooks[i][1];
    }
    int64_t moves = spread(rows, n) + spread(columns, n);
    free(rows);
    free(columns);
    return moves;
}

int main(void) {
    static int64_t boards[BOARDS][N][2];
    static char taken[N * N];
    for (int b = 0; b < BOARDS; b++) {
        memset(taken, 0, sizeof(taken));
        int64_t count = 0;
        while (count < N) {
            int64_t r = next_random() * 32768;
            int64_t cell = (r + next_random()) % (N * N);
            if (!taken[cell]) {
                taken[cell] = 1;
                boards[b][count][0] = cell / N;
                boards[b][count][1] = cell % N;
                count++;
            }
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 200; round++) {
        for (int b = 0; b < BOARDS; b++) {
            int64_t moves = min_moves(boards[b], N);
            total += moves;
            check = (check * 31 + moves) % 1000000007;
        }
    }
    printf("200 boards of 500 rooks, 200 rounds: moves sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

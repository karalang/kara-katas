// LeetCode #3256 -- three rooks in three different rows and columns.
// In any best placement, each rook can be moved to one of the three
// best cells of its own row: the other two rooks block at most two
// columns, so one of the row's top three is free and no worse. So each
// row keeps its top three cells, found in one pass, and every triple
// of rows tries its 27 combinations. O(m n + m^3)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define BOARDS 10
#define ROWS 100
#define COLS 100

typedef struct {
    int64_t value, col;
} Cell;

typedef struct {
    Cell *cells;
    int64_t len;
} Top;

static int64_t seed = 3256;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static Top top_three(const int64_t *row, int64_t n) {
    // the three largest cells of the row, as (value, column), best first;
    // room for a fourth, pushed and then popped
    Top top = {malloc(sizeof(Cell) * 4), 0};
    for (int64_t col = 0; col < n; col++) {
        top.cells[top.len++] = (Cell){row[col], col};
        int64_t i = top.len - 1;
        while (i > 0 && top.cells[i].value > top.cells[i - 1].value) {
            Cell t = top.cells[i];
            top.cells[i] = top.cells[i - 1];
            top.cells[i - 1] = t;
            i--;
        }
        if (top.len > 3) top.len--;
    }
    return top;
}

static int64_t maximum_value_sum(int64_t **board, int64_t m, int64_t n) {
    Top *tops = malloc(sizeof(Top) * m);
    for (int64_t r = 0; r < m; r++) tops[r] = top_three(board[r], n);
    int64_t best = INT64_MIN;
    for (int64_t r1 = 0; r1 < m; r1++)
        for (int64_t r2 = r1 + 1; r2 < m; r2++)
            for (int64_t r3 = r2 + 1; r3 < m; r3++)
                for (int64_t a = 0; a < tops[r1].len; a++) {
                    Cell x = tops[r1].cells[a];
                    for (int64_t b = 0; b < tops[r2].len; b++) {
                        Cell y = tops[r2].cells[b];
                        if (y.col == x.col) continue;
                        for (int64_t c = 0; c < tops[r3].len; c++) {
                            Cell z = tops[r3].cells[c];
                            if (z.col != x.col && z.col != y.col && x.value + y.value + z.value > best)
                                best = x.value + y.value + z.value;
                        }
                    }
                }
    for (int64_t r = 0; r < m; r++) free(tops[r].cells);
    free(tops);
    return best;
}

static int64_t **random_board(int64_t m, int64_t n, int64_t low, int64_t high) {
    // an m by n board of values from low to high; a value is drawn from
    // two random numbers, since one reaches only 32767
    int64_t **board = malloc(sizeof(int64_t *) * m);
    for (int64_t r = 0; r < m; r++) {
        board[r] = malloc(sizeof(int64_t) * n);
        for (int64_t c = 0; c < n; c++) {
            int64_t a = next_random();
            int64_t b = next_random();
            board[r][c] = low + (a * 32768 + b) % (high - low + 1);
        }
    }
    return board;
}

int main(void) {
    // 10 boards of 100 rows by 100 columns, the constraints' most, with
    // values from -10^9 to 10^9, all drawn before any is answered
    int64_t **boards[BOARDS];
    for (int b = 0; b < BOARDS; b++) boards[b] = random_board(ROWS, COLS, -1000000000, 1000000000);
    int64_t total = 0, check = 0;
    for (int b = 0; b < BOARDS; b++) {
        int64_t best = maximum_value_sum(boards[b], ROWS, COLS);
        total += best;
        check = (check * 31 + best + 3000000000LL) % 1000000007;
    }
    for (int b = 0; b < BOARDS; b++) {
        for (int r = 0; r < ROWS; r++) free(boards[b][r]);
        free(boards[b]);
    }
    printf("10 boards of 100 by 100: best sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

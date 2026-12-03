// LeetCode #3257 -- O(m n), kata 3256's middle arm: name the rooks by
// row, top to bottom. For every row that could hold the middle rook,
// the rook above needs only the best value each column reaches in the
// rows above, and only the three best of those columns; the same
// below. Prefix and suffix tops are kept as running per-column maxima,
// and each middle row tries its own top three against them: 27
// combinations a row.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BOARDS 16
#define ROWS 500
#define COLS 500

typedef struct {
    int64_t value, col;
} Cell;

typedef struct {
    Cell *cells;
    int64_t len;
} Top;

static int64_t seed = 3257;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static Top top_three(const int64_t *values, int64_t n) {
    // the three largest entries, as (value, column), best first; room
    // for a fourth, pushed and then popped
    Top top = {malloc(sizeof(Cell) * 4), 0};
    for (int64_t col = 0; col < n; col++) {
        top.cells[top.len++] = (Cell){values[col], col};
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
    // below[r]: the top three column maxima over rows r+1 .. m-1
    Top *below = calloc(m, sizeof(Top));
    int64_t *column_best = malloc(sizeof(int64_t) * n);
    for (int64_t c = 0; c < n; c++) column_best[c] = INT64_MIN;
    for (int64_t r = m - 1; r >= 1; r--) {
        for (int64_t c = 0; c < n; c++)
            if (board[r][c] > column_best[c]) column_best[c] = board[r][c];
        below[r - 1] = top_three(column_best, n);
    }
    int64_t best = INT64_MIN;
    int64_t *column_above = malloc(sizeof(int64_t) * n);
    memcpy(column_above, board[0], sizeof(int64_t) * n);
    for (int64_t r = 1; r < m - 1; r++) {
        Top above = top_three(column_above, n);
        Top middle = top_three(board[r], n);
        for (int64_t a = 0; a < above.len; a++) {
            Cell x = above.cells[a];
            for (int64_t b = 0; b < middle.len; b++) {
                Cell y = middle.cells[b];
                if (y.col == x.col) continue;
                for (int64_t k = 0; k < below[r].len; k++) {
                    Cell z = below[r].cells[k];
                    if (z.col != x.col && z.col != y.col && x.value + y.value + z.value > best)
                        best = x.value + y.value + z.value;
                }
            }
        }
        free(above.cells);
        free(middle.cells);
        for (int64_t c = 0; c < n; c++)
            if (board[r][c] > column_above[c]) column_above[c] = board[r][c];
    }
    for (int64_t r = 0; r < m; r++) free(below[r].cells);
    free(below);
    free(column_best);
    free(column_above);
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
    // 16 boards of 500 rows by 500 columns, the constraints' most, with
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
    printf("16 boards of 500 by 500: best sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

// LeetCode #3242 -- the values are 0 to n * n - 1, each once, so the
// constructor records each value's row and column; a sum reads the
// cell and adds its four side or four corner neighbours that lie in
// the grid. O(n^2) to build, O(1) a query

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define SIDE 10
#define QUERIES 200
#define GRIDS 3000

typedef struct {
    int64_t n;
    int64_t *grid; /* row by row */
    int64_t *row_at, *column_at;
} neighbor_sum_t;

static const int64_t SIDES[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
static const int64_t CORNERS[4][2] = {{-1, -1}, {-1, 1}, {1, -1}, {1, 1}};

static neighbor_sum_t neighbor_sum_new(int64_t n, const int64_t *grid) {
    neighbor_sum_t s;
    s.n = n;
    s.grid = malloc(sizeof(int64_t) * n * n);
    s.row_at = malloc(sizeof(int64_t) * n * n);
    s.column_at = malloc(sizeof(int64_t) * n * n);
    for (int64_t r = 0; r < n; r++) {
        for (int64_t c = 0; c < n; c++) {
            s.grid[r * n + c] = grid[r * n + c];
            s.row_at[grid[r * n + c]] = r;
            s.column_at[grid[r * n + c]] = c;
        }
    }
    return s;
}

static void neighbor_sum_free(neighbor_sum_t *s) {
    free(s->grid);
    free(s->row_at);
    free(s->column_at);
}

static int64_t around(const neighbor_sum_t *s, int64_t value, const int64_t (*steps)[2]) {
    int64_t n = s->n, r = s->row_at[value], c = s->column_at[value], sum = 0;
    for (int k = 0; k < 4; k++) {
        int64_t y = r + steps[k][0], x = c + steps[k][1];
        if (y >= 0 && y < n && x >= 0 && x < n) {
            sum += s->grid[y * n + x];
        }
    }
    return sum;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 3000 grids of 10 by 10, the constraints' most, each asked 200
       queries, 2 n^2, the constraints' most; all drawn before any is
       answered, each answered 8 rounds over */
    int64_t seed = 3242;
    static int64_t grids[GRIDS][SIDE * SIDE];
    static int64_t ops[GRIDS][QUERIES][2];
    for (int t = 0; t < GRIDS; t++) {
        int64_t *values = grids[t];
        for (int64_t k = 0; k < SIDE * SIDE; k++) {
            values[k] = k;
        }
        for (int64_t i = SIDE * SIDE - 1; i >= 1; i--) {
            int64_t j = next_random(&seed) % (i + 1);
            int64_t swap = values[i];
            values[i] = values[j];
            values[j] = swap;
        }
        for (int q = 0; q < QUERIES; q++) {
            ops[t][q][0] = next_random(&seed) % 2;
            ops[t][q][1] = next_random(&seed) % (SIDE * SIDE);
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 8; round++) {
        for (int t = 0; t < GRIDS; t++) {
            neighbor_sum_t service = neighbor_sum_new(SIDE, grids[t]);
            for (int q = 0; q < QUERIES; q++) {
                int64_t s = around(&service, ops[t][q][1], ops[t][q][0] == 0 ? SIDES : CORNERS);
                total += s;
                check = (check * 31 + s) % 1000000007;
            }
            neighbor_sum_free(&service);
        }
    }
    printf("3000 grids of 10 by 10, 200 queries each, 8 rounds: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

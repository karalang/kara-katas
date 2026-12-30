/*
 * Bench for LeetCode #3651: the star
 * arm on 60 cases generated in the
 * loop. Each case is an 80x80 grid --
 * the constraint ceiling -- with k = 10
 * teleports, cell values drawn from the
 * LCG seeded 3651 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- as draw %
 * 10000, row by row, continuing across
 * cases. Every case sorts the 6400
 * cells by value once, then runs eleven
 * layers (the no-teleport layer and one
 * per teleport), each a
 * descending-value teleport sweep plus
 * a row-major relaxation sweep; there
 * is no early exit, so every case does
 * the full work whether or not a
 * teleport happens to reach the
 * destination for free. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + ans)
 * % 1000000007 and prints "60 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define SIDE 80
#define CELLS (SIDE * SIDE)

static i64 grid[SIDE][SIDE];
static i64 dp[CELLS];
static i64 ndp[CELLS];

typedef struct {
    i64 value;
    i64 idx;
} Cell;

static Cell cells[CELLS];

static int cell_cmp(const void *a,
        const void *b) {
    const Cell *ca = (const Cell *)a;
    const Cell *cb = (const Cell *)b;
    if (ca->value != cb->value) {
        return ca->value < cb->value
            ? -1 : 1;
    }
    if (ca->idx != cb->idx) {
        return ca->idx < cb->idx ? -1 : 1;
    }
    return 0;
}

static void relax(i64 *labels) {
    for (i64 i = 0; i < SIDE; i++) {
        for (i64 j = 0; j < SIDE; j++) {
            if (i == 0 && j == 0) continue;
            i64 idx = i * SIDE + j;
            i64 best = 4000000000LL;
            if (i > 0
                    && labels[idx - SIDE]
                        < best) {
                best = labels[idx - SIDE];
            }
            if (j > 0
                    && labels[idx - 1]
                        < best) {
                best = labels[idx - 1];
            }
            if (best < 4000000000LL
                    && best + grid[i][j]
                        < labels[idx]) {
                labels[idx] = best
                    + grid[i][j];
            }
        }
    }
}

static i64 min_cost(i64 k) {
    i64 teleports = k < 0 ? 0 : k;
    for (i64 i = 0; i < SIDE; i++) {
        for (i64 j = 0; j < SIDE; j++) {
            cells[i * SIDE + j].value
                = grid[i][j];
            cells[i * SIDE + j].idx
                = i * SIDE + j;
        }
    }
    qsort(cells, CELLS, sizeof(Cell),
        cell_cmp);
    for (i64 i = 0; i < CELLS; i++) {
        dp[i] = 4000000000LL;
    }
    dp[0] = 0;
    relax(dp);
    i64 ans = dp[CELLS - 1];
    for (i64 t = 0; t < teleports; t++) {
        for (i64 i = 0; i < CELLS; i++) {
            ndp[i] = 4000000000LL;
        }
        i64 best = 4000000000LL;
        i64 p = CELLS;
        while (p > 0) {
            i64 q = p - 1;
            while (q > 0
                    && cells[q - 1].value
                        == cells[p - 1].value) {
                q--;
            }
            for (i64 r = q; r < p; r++) {
                if (dp[cells[r].idx]
                        < best) {
                    best = dp[cells[r].idx];
                }
            }
            for (i64 r = q; r < p; r++) {
                ndp[cells[r].idx] = best;
            }
            p = q;
        }
        relax(ndp);
        for (i64 i = 0; i < CELLS; i++) {
            dp[i] = ndp[i];
        }
        if (dp[CELLS - 1] < ans) {
            ans = dp[CELLS - 1];
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3651;
    i64 check = 0;
    for (i64 c = 0; c < 60; c++) {
        for (i64 i = 0; i < SIDE; i++) {
            for (i64 j = 0; j < SIDE; j++) {
                grid[i][j] =
                    next_random(&state)
                    % 10000;
            }
        }
        i64 ans = min_cost(10);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("60 cases: checksum %lld\n",
        check);
    return 0;
}

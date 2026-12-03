// LeetCode #3240 -- with every row and every column a palindrome, the
// cells fall into groups of four mirrored across both middles, each
// made all 0s or all 1s for the fewer flips. An odd middle row or
// column pairs its cells two by two; a pair that differs costs a flip,
// and the pairs of 1s must hold a multiple of four 1s, which costs 2
// more only when no differing pair can be turned to fix the count. The
// centre cell of an odd by odd grid must be 0. O(m n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t m, n;
    int64_t *cells; /* row by row */
} grid_t;

static int64_t min_flips(const grid_t *g) {
    int64_t m = g->m, n = g->n;
    const int64_t *a = g->cells;
    int64_t flips = 0;
    for (int64_t i = 0; i < m / 2; i++) {
        for (int64_t j = 0; j < n / 2; j++) {
            int64_t ones = a[i * n + j] + a[i * n + n - 1 - j] + a[(m - 1 - i) * n + j] + a[(m - 1 - i) * n + n - 1 - j];
            flips += ones < 4 - ones ? ones : 4 - ones;
        }
    }
    /* the cells of an odd middle row or column, in mirrored pairs */
    int64_t differing = 0, paired_ones = 0;
    if (m % 2 == 1) {
        int64_t row = m / 2;
        for (int64_t j = 0; j < n / 2; j++) {
            if (a[row * n + j] != a[row * n + n - 1 - j]) {
                differing++;
            } else if (a[row * n + j] == 1) {
                paired_ones += 2;
            }
        }
    }
    if (n % 2 == 1) {
        int64_t column = n / 2;
        for (int64_t i = 0; i < m / 2; i++) {
            if (a[i * n + column] != a[(m - 1 - i) * n + column]) {
                differing++;
            } else if (a[i * n + column] == 1) {
                paired_ones += 2;
            }
        }
    }
    flips += differing > 0 ? differing : paired_ones % 4;
    if (m % 2 == 1 && n % 2 == 1) {
        flips += a[(m / 2) * n + n / 2];
    }
    return flips;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 30 grids of up to 200000 cells, the constraints' most, 100 to 999
       rows, a 1 one time in 2 to 5; all drawn before any is answered,
       each answered 8 rounds over */
    int64_t seed = 3240;
    grid_t grids[30];
    for (int t = 0; t < 30; t++) {
        int64_t m = 100 + next_random(&seed) % 900;
        int64_t one_in = 2 + next_random(&seed) % 4;
        int64_t n = 200000 / m;
        grids[t].m = m;
        grids[t].n = n;
        grids[t].cells = malloc(sizeof(int64_t) * m * n);
        for (int64_t k = 0; k < m * n; k++) {
            grids[t].cells[k] = next_random(&seed) % one_in == 0 ? 1 : 0;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 8; round++) {
        for (int t = 0; t < 30; t++) {
            int64_t flips = min_flips(&grids[t]);
            total += flips;
            check = (check * 31 + flips) % 1000000007;
        }
    }
    for (int t = 0; t < 30; t++) {
        free(grids[t].cells);
    }
    printf("30 grids of up to 200000 cells, 8 rounds: flip sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

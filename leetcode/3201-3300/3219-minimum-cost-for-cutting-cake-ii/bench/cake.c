// Mirror of cake.kara (the ★ arm) and its bench: the two lists copied
// and sorted dearest first with qsort, then merged.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CAKES 4
#define LINES 99999

static int64_t seed = 3219;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int dearest_first(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x < y) - (x > y);
}

static int64_t minimum_cost(int64_t m, int64_t n, const int64_t *horizontal, const int64_t *vertical) {
    int64_t *rows = malloc((m > 1 ? m - 1 : 1) * sizeof *rows);
    int64_t *cols = malloc((n > 1 ? n - 1 : 1) * sizeof *cols);
    memcpy(rows, horizontal, (m - 1) * sizeof *rows);
    memcpy(cols, vertical, (n - 1) * sizeof *cols);
    qsort(rows, m - 1, sizeof *rows, dearest_first);
    qsort(cols, n - 1, sizeof *cols, dearest_first);
    int64_t i = 0, j = 0, total = 0;
    while (i < m - 1 || j < n - 1) {
        if (j == n - 1 || (i < m - 1 && rows[i] >= cols[j])) {
            total += rows[i] * (j + 1);
            i++;
        } else {
            total += cols[j] * (i + 1);
            j++;
        }
    }
    free(rows);
    free(cols);
    return total;
}

int main(void) {
    static int64_t horizontal[CAKES][LINES], vertical[CAKES][LINES];
    for (int t = 0; t < CAKES; t++) {
        for (int k = 0; k < LINES; k++) horizontal[t][k] = 1 + next_random() % 1000;
        for (int k = 0; k < LINES; k++) vertical[t][k] = 1 + next_random() % 1000;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 10; round++) {
        for (int t = 0; t < CAKES; t++) {
            int64_t cost = minimum_cost(100000, 100000, horizontal[t], vertical[t]);
            total += cost;
            check = (check * 31 + cost) % 1000000007;
        }
    }
    printf("4 cakes of 100000 x 100000, 10 rounds: cost sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

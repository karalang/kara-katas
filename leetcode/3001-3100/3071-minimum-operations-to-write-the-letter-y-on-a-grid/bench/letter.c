// LeetCode #3071 -- the bench twin of letter.kara in C.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t minimum_operations_to_write_y(const int64_t *grid, int64_t n) {
    int64_t half = n / 2;
    int64_t on_y[3] = {0, 0, 0}, off_y[3] = {0, 0, 0};
    for (int64_t i = 0; i < n; i++) {
        for (int64_t j = 0; j < n; j++) {
            int in_y = i <= half ? (j == i || j == n - 1 - i) : j == half;
            if (in_y) {
                on_y[grid[i * n + j]]++;
            } else {
                off_y[grid[i * n + j]]++;
            }
        }
    }
    int64_t y_cells = on_y[0] + on_y[1] + on_y[2];
    int64_t rest = n * n - y_cells;
    int64_t best = INT64_MAX;
    for (int a = 0; a < 3; a++) {
        for (int b = 0; b < 3; b++) {
            if (a != b) {
                int64_t c = y_cells - on_y[a] + rest - off_y[b];
                if (c < best) {
                    best = c;
                }
            }
        }
    }
    return best;
}

static int64_t seed = 3071;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 2000, size = 49, rounds = 10;
    int64_t *grids = malloc(sizeof *grids * count * size * size);
    for (int64_t i = 0; i < count * size * size; i++) {
        grids[i] = next_random() % 3;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t g = 0; g < count; g++) {
            check = (check * 31 + minimum_operations_to_write_y(grids + g * size * size, size) + round) % 1000000007;
        }
    }
    printf("%lld grids of %lld x %lld, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)size, (long long)rounds, (long long)check);
    free(grids);
    return 0;
}

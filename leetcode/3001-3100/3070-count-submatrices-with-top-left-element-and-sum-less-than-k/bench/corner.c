// LeetCode #3070 -- the bench twin of corner.kara in C: the prefix table
// one block of (rows + 1) x (cols + 1), calloc'd per call.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t count_submatrices(const int64_t *grid, int64_t rows, int64_t cols, int64_t k) {
    int64_t w = cols + 1;
    int64_t *prefix = calloc((rows + 1) * w, sizeof *prefix);
    int64_t count = 0;
    for (int64_t i = 0; i < rows; i++) {
        for (int64_t j = 0; j < cols; j++) {
            int64_t s = prefix[i * w + j + 1] + prefix[(i + 1) * w + j] - prefix[i * w + j] + grid[i * cols + j];
            prefix[(i + 1) * w + j + 1] = s;
            if (s <= k) {
                count++;
            }
        }
    }
    free(prefix);
    return count;
}

static int64_t seed = 3070;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 3, size = 1000, rounds = 10;
    int64_t *grids = malloc(sizeof *grids * count * size * size);
    for (int64_t i = 0; i < count * size * size; i++) {
        grids[i] = next_random() % 1001;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t g = 0; g < count; g++) {
            int64_t found = count_submatrices(grids + g * size * size, size, size, 50000000 * (round + 1));
            check = (check * 31 + found) % 1000000007;
        }
    }
    printf("%lld grids of %lld x %lld, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)size, (long long)rounds, (long long)check);
    free(grids);
    return 0;
}

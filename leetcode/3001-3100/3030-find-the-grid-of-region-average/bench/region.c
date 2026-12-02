// LeetCode #3030: Find the Grid of Region Average -- the bench twin of
// region.kara: every 3 by 3 window tried, its average added to each cell
// of a region, and a cell with any region given its sum over its count.
// The grids are flat arrays, row after row.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t *result_grid(const int64_t *image, int64_t m, int64_t n, int64_t threshold) {
    int64_t *sum = calloc(m * n, sizeof(int64_t));
    int64_t *count = calloc(m * n, sizeof(int64_t));
    for (int64_t i = 0; i < m - 2; i++)
        for (int64_t j = 0; j < n - 2; j++) {
            int region = 1;
            int64_t total = 0;
            for (int64_t r = i; r < i + 3; r++)
                for (int64_t c = j; c < j + 3; c++) {
                    total += image[r * n + c];
                    if (c + 1 < j + 3 && llabs(image[r * n + c] - image[r * n + c + 1]) > threshold)
                        region = 0;
                    if (r + 1 < i + 3 && llabs(image[r * n + c] - image[(r + 1) * n + c]) > threshold)
                        region = 0;
                }
            if (region)
                for (int64_t r = i; r < i + 3; r++)
                    for (int64_t c = j; c < j + 3; c++) {
                        sum[r * n + c] += total / 9;
                        count[r * n + c]++;
                    }
        }
    int64_t *result = malloc(m * n * sizeof(int64_t));
    memcpy(result, image, m * n * sizeof(int64_t));
    for (int64_t k = 0; k < m * n; k++)
        if (count[k] > 0)
            result[k] = sum[k] / count[k];
    free(sum);
    free(count);
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 10, side = 500, rounds = 3;
    int64_t seed = 3030;
    int64_t *cases = malloc(count * side * side * sizeof(int64_t));
    for (int64_t k = 0; k < count; k++)
        for (int64_t i = 0; i < side; i++)
            for (int64_t j = 0; j < side; j++)
                cases[(k * side + i) * side + j] = (i * 2 + j * 3 + next_random(&seed) % 8) % 256;
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t k = 0; k < count; k++) {
            int64_t *result = result_grid(cases + k * side * side, side, side, 10);
            for (int64_t x = 0; x < side * side; x++)
                check = (check * 31 + result[x] + round) % 1000000007;
            free(result);
        }
    printf("%lld images of %lld by %lld, %lld rounds: checksum %lld\n", (long long)count, (long long)side, (long long)side, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

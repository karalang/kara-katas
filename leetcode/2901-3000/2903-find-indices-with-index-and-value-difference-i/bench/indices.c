// LeetCode #2903: Find Indices With Index and Value Difference I -- the
// bench's C mirror (see indices.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2903;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void find_indices(const int64_t *nums, int64_t n, int64_t d, int64_t v, int64_t pair[2]) {
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = i + d; j < n; j++)
            if (llabs(nums[i] - nums[j]) >= v) {
                pair[0] = i;
                pair[1] = j;
                return;
            }
    pair[0] = pair[1] = -1;
}

int main(void) {
    enum { COUNT = 100000, ROUNDS = 20, N = 100 };
    int64_t (*nums)[N] = malloc(sizeof(int64_t[COUNT][N]));
    int64_t *ds = malloc(sizeof(int64_t) * COUNT), *vs = malloc(sizeof(int64_t) * COUNT);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = next_random() % 51;
        ds[c] = next_random() % (N + 1);
        vs[c] = next_random() % 51;
    }
    int64_t found = 0, check = 0, pair[2];
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            find_indices(nums[c], N, ds[c], vs[c], pair);
            if (pair[0] >= 0) found++;
            check = (check * 31 + (pair[0] + 1) * 101 + pair[1] + 1 + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: %lld pairs found, checksum %lld\n", COUNT, N, ROUNDS, (long long)found, (long long)check);
    free(nums);
    free(ds);
    free(vs);
    return 0;
}

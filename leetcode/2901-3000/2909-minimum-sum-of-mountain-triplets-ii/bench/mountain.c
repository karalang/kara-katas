// LeetCode #2909: Minimum Sum of Mountain Triplets II -- the bench's C
// mirror (see mountain.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2909;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t minimum_sum(const int64_t *nums, int64_t n, int64_t *after) {
    after[n - 1] = INT64_MAX;
    for (int64_t k = n - 2; k >= 0; k--) after[k] = after[k + 1] < nums[k + 1] ? after[k + 1] : nums[k + 1];
    int64_t before = nums[0], best = INT64_MAX;
    for (int64_t j = 1; j < n - 1; j++) {
        if (before < nums[j] && after[j] < nums[j] && before + nums[j] + after[j] < best) best = before + nums[j] + after[j];
        if (nums[j] < before) before = nums[j];
    }
    return best == INT64_MAX ? -1 : best;
}

int main(void) {
    enum { COUNT = 100, ROUNDS = 5, N = 100000 };
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *after = malloc(sizeof(int64_t) * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t a = next_random();
        int64_t top = 1 + (a * 32768 + next_random()) % 100000000;
        for (int i = 0; i < N; i++) {
            int64_t b = next_random();
            cases[(int64_t)c * N + i] = 1 + (b * 32768 + next_random()) % top;
        }
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t best = minimum_sum(cases + (int64_t)c * N, N, after);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: sums total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    free(cases);
    free(after);
    return 0;
}

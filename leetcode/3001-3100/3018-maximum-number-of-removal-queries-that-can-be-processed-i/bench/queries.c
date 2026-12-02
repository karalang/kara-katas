// LeetCode #3018: Maximum Number of Removal Queries That Can Be
// Processed I -- the bench twin of queries.kara: best[i][j], the most
// queries answered with nums[i..=j] left, each from one more value on
// either side, and the last value left answering one more.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t answers(int64_t done, int64_t value, const int64_t *queries, int64_t m) {
    return done < m && value >= queries[done] ? done + 1 : done;
}

static int64_t maximum_processable_queries(const int64_t *nums, int64_t n, const int64_t *queries, int64_t m) {
    int64_t *best = calloc(n * n, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        for (int64_t j = n - 1; j >= i; j--) {
            int64_t here = 0;
            if (i > 0) {
                int64_t v = answers(best[(i - 1) * n + j], nums[i - 1], queries, m);
                if (v > here) here = v;
            }
            if (j + 1 < n) {
                int64_t v = answers(best[i * n + j + 1], nums[j + 1], queries, m);
                if (v > here) here = v;
            }
            best[i * n + j] = here;
        }
    }
    int64_t most = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t v = answers(best[i * n + i], nums[i], queries, m);
        if (v > most) most = v;
    }
    free(best);
    return most;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 20, n = 1000, rounds = 5;
    int64_t seed = 3018;
    int64_t *nums = malloc(count * n * sizeof(int64_t)), *queries = malloc(count * n * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++) nums[c * n + i] = 1 + next_random(&seed) % 1000;
        for (int64_t i = 0; i < n; i++) queries[c * n + i] = 1 + next_random(&seed) % 1000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + maximum_processable_queries(nums + c * n, n, queries + c * n, n) + round) % 1000000007;
    printf("%lld cases of %lld values and %lld queries, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)n, (long long)rounds, (long long)check);
    free(nums);
    free(queries);
    return 0;
}

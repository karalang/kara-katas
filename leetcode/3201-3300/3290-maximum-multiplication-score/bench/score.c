// LeetCode #3290 -- the bench, in C, the same as score.kara: best[j] is
// the largest score with the first j values of a matched to indices of b
// seen so far; each b[i] extends every stage by one, the stages taken
// from the last down so that b[i] is used at most once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_score(const int64_t *a, const int64_t *b, size_t n) {
    int64_t none = INT64_MIN / 2;
    int64_t best[5] = {0, none, none, none, none};
    for (size_t i = 0; i < n; i++) {
        for (int j = 3; j >= 0; j--) {
            int64_t take = best[j] + a[j] * b[i];
            if (take > best[j + 1]) best[j + 1] = take;
        }
    }
    return best[4];
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value_of(int64_t limit) {
    int64_t high = next_random();
    int64_t low = next_random();
    return (high * 32768 + low) % (2 * limit + 1) - limit;
}

int main(void) {
    // 45 cases of b with 100000 values, the constraints' most, and a,
    // everything from -10^5 to 10^5, all drawn before any is answered
    enum { CASES = 45, N = 100000 };
    seed = 3290;
    int64_t *as = malloc(CASES * 4 * sizeof(int64_t));
    int64_t *bs = malloc((size_t)CASES * N * sizeof(int64_t));
    for (size_t c = 0; c < CASES; c++) {
        for (int j = 0; j < 4; j++) as[c * 4 + j] = value_of(100000);
        for (size_t i = 0; i < N; i++) bs[c * N + i] = value_of(100000);
    }
    int64_t total = 0, check = 0;
    for (size_t c = 0; c < CASES; c++) {
        int64_t score = max_score(as + c * 4, bs + c * N, N);
        total += score;
        check = (check * 31 + score % 1000000007 + 1000000007) % 1000000007;
    }
    free(bs);
    free(as);
    printf("45 cases of 100000 values: score sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

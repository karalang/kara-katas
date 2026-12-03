// LeetCode #3282 -- the bench, in C, the same as reach.kara: the score is
// the sum, over the first n - 1 places, of the largest value so far.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t find_maximum_score(const int64_t *nums, int n) {
    int64_t best = 0, score = 0;
    for (int i = 0; i < n - 1; i++) {
        if (nums[i] > best) best = nums[i];
        score += best;
    }
    return score;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 60 arrays of 100000 values from 1 to 10^5, the constraints' most,
    // all drawn before any is answered; each answered 5 times, from
    // index 0, 1, 2, 3 and 4 on
    int64_t seed = 3282;
    int64_t *arrays = malloc(sizeof(int64_t) * 60 * 100000);
    for (int a = 0; a < 60; a++)
        for (int i = 0; i < 100000; i++) {
            int64_t hi = next_random(&seed);
            arrays[(int64_t)a * 100000 + i] = 1 + (hi * 32768 + next_random(&seed)) % 100000;
        }
    int64_t total = 0, check = 0;
    for (int a = 0; a < 60; a++) {
        for (int skip = 0; skip < 5; skip++) {
            int n = 100000 - skip;
            int64_t *copy = malloc(sizeof(int64_t) * n);
            memcpy(copy, arrays + (int64_t)a * 100000 + skip, sizeof(int64_t) * n);
            int64_t score = find_maximum_score(copy, n);
            free(copy);
            total += score;
            check = (check * 31 + score) % 1000000007;
        }
    }
    free(arrays);
    printf("60 arrays of 100000 values, 5 starts: score sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

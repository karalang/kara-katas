// LeetCode #2918: Minimum Equal Sum of Two Arrays After Replacing Zeros
// -- the bench's C mirror (see sum.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2918;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t min_sum(const int64_t *nums1, const int64_t *nums2, int64_t n) {
    int64_t low1 = 0, zeros1 = 0, low2 = 0, zeros2 = 0;
    for (int64_t i = 0; i < n; i++) {
        low1 += nums1[i];
        if (nums1[i] == 0) {
            low1 += 1;
            zeros1 += 1;
        }
    }
    for (int64_t i = 0; i < n; i++) {
        low2 += nums2[i];
        if (nums2[i] == 0) {
            low2 += 1;
            zeros2 += 1;
        }
    }
    if ((low1 < low2 && zeros1 == 0) || (low2 < low1 && zeros2 == 0)) return -1;
    return low1 > low2 ? low1 : low2;
}

static void random_array(int64_t *out, int64_t n, int64_t zero_odds) {
    for (int64_t i = 0; i < n; i++) {
        if (zero_odds > 0 && next_random() % zero_odds == 0) {
            out[i] = 0;
        } else {
            int64_t hi = next_random();
            out[i] = 1 + (hi * 32768 + next_random()) % 1000000;
        }
    }
}

int main(void) {
    enum { COUNT = 100, ROUNDS = 10, N = 100000 };
    const int64_t odds[3] = {2, 50, 0};
    int64_t *cases = malloc(sizeof(int64_t) * 2 * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        random_array(cases + (int64_t)(2 * c) * N, N, odds[c % 3]);
        random_array(cases + (int64_t)(2 * c + 1) * N, N, odds[c / 3 % 3]);
    }
    int64_t none = 0, check = 0;
    for (int r = 0; r < ROUNDS; r++)
        for (int c = 0; c < COUNT; c++) {
            int64_t answer = min_sum(cases + (int64_t)(2 * c) * N, cases + (int64_t)(2 * c + 1) * N, N);
            if (answer < 0) none++;
            check = (check * 31 + answer + 1) % 1000000007;
        }
    printf("%d pairs of %d, %d rounds: %lld with no equal sum, checksum %lld\n", COUNT, N, ROUNDS, (long long)none,
           (long long)check);
    free(cases);
    return 0;
}

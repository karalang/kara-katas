// LeetCode #3336 -- the bench in C, the ★ arm: a table by the gcd of the
// first subsequence and the gcd of the second, 0 standing for one still
// empty: each number is left out, or joins the first, or joins the
// second, moving its count to the new pair of gcds. The answer is the
// pairs whose two gcds are the same and not 0.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define ARRAYS 4
#define N 200

static int64_t gcd(int64_t a, int64_t b) { return b == 0 ? a : gcd(b, a % b); }

static int64_t subsequence_pair_count(const int64_t *nums, int n) {
    int64_t m = 0;
    for (int i = 0; i < n; i++)
        if (nums[i] > m) m = nums[i];
    int64_t side = m + 1;
    int64_t *ways = calloc(side * side, sizeof(int64_t));
    int64_t *next = malloc(side * side * sizeof(int64_t));
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        int64_t x = nums[i];
        memcpy(next, ways, side * side * sizeof(int64_t));
        for (int64_t g1 = 0; g1 < side; g1++) {
            for (int64_t g2 = 0; g2 < side; g2++) {
                int64_t w = ways[g1 * side + g2];
                if (w != 0) {
                    int64_t first = gcd(g1, x);
                    next[first * side + g2] = (next[first * side + g2] + w) % MOD;
                    int64_t second = gcd(g2, x);
                    next[g1 * side + second] = (next[g1 * side + second] + w) % MOD;
                }
            }
        }
        int64_t *t = ways;
        ways = next;
        next = t;
    }
    int64_t count = 0;
    for (int64_t g = 1; g < side; g++) count = (count + ways[g * side + g]) % MOD;
    free(ways);
    free(next);
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 4 arrays of 200 numbers, the constraints' most, from 1 to 200, the
    // largest, all drawn before any is answered
    int64_t seed = 3336;
    int64_t arrays[ARRAYS][N];
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < N; i++) arrays[a][i] = 1 + next_random(&seed) % 200;
    int64_t total = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        int64_t count = subsequence_pair_count(arrays[a], N);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    printf("%d arrays of 200 numbers: sum %lld, checksum %lld\n", ARRAYS, (long long)total, (long long)check);
    return 0;
}

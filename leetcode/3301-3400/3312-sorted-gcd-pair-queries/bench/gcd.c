// LeetCode #3312 -- the bench, in C, the same as gcd.kara: pairs
// counted by their gcd from the top down, m(m - 1)/2 pairs among the m
// multiples of g less those already counted at 2g, 3g, ...; running
// totals over g, and each query answered by a binary search for the
// first total past it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void gcd_values(const int64_t *nums, int64_t n, const int64_t *queries, int64_t q, int64_t *out) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++) if (nums[i] > top) top = nums[i];
    int64_t *count = calloc((size_t)top + 1, sizeof(int64_t));
    int64_t *exact = calloc((size_t)top + 1, sizeof(int64_t));
    int64_t *upto = calloc((size_t)top + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) count[nums[i]]++;
    for (int64_t g = top; g >= 1; g--) {
        int64_t m = 0, above = 0;
        for (int64_t k = g; k <= top; k += g) m += count[k];
        for (int64_t k = 2 * g; k <= top; k += g) above += exact[k];
        exact[g] = m * (m - 1) / 2 - above;
    }
    for (int64_t g = 1; g <= top; g++) upto[g] = upto[g - 1] + exact[g];
    for (int64_t i = 0; i < q; i++) {
        int64_t lo = 0, hi = top + 1;
        while (lo < hi) {
            int64_t mid = (lo + hi) / 2;
            if (upto[mid] <= queries[i]) lo = mid + 1;
            else hi = mid;
        }
        out[i] = lo;
    }
    free(count);
    free(exact);
    free(upto);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 30 arrays of 100000 numbers from 1 to 50000, the constraints' most,
    // each with 100000 queries over all its pairs, all drawn before any
    // is answered
    const int64_t n = 100000;
    const int64_t pairs = n * (n - 1) / 2;
    int64_t seed = 3312;
    int64_t *nums[30], *queries[30];
    for (int c = 0; c < 30; c++) {
        nums[c] = malloc((size_t)n * sizeof(int64_t));
        queries[c] = malloc((size_t)n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) nums[c][i] = 1 + next_random(&seed) % 50000;
        for (int64_t i = 0; i < n; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            int64_t d = next_random(&seed);
            queries[c][i] = ((a * 32768 + b) * 32768 + d) % pairs;
        }
    }
    int64_t *out = malloc((size_t)n * sizeof(int64_t));
    int64_t total = 0, check = 0;
    for (int c = 0; c < 30; c++) {
        gcd_values(nums[c], n, queries[c], n, out);
        for (int64_t i = 0; i < n; i++) {
            total += out[i];
            check = (check * 31 + out[i]) % 1000000007;
        }
        free(nums[c]);
        free(queries[c]);
    }
    free(out);
    printf("30 arrays of %lld numbers: sum %lld, checksum %lld\n", (long long)n, (long long)total, (long long)check);
    return 0;
}

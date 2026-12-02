// LeetCode #3131 -- the ★ arm in C: x is the smallest of nums2 less the
// smallest of nums1.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t smallest(const int64_t *v, int64_t n) {
    int64_t best = v[0];
    for (int64_t i = 1; i < n; i++) if (v[i] < best) best = v[i];
    return best;
}

static int64_t added_integer(const int64_t *nums1, const int64_t *nums2, int64_t n) {
    return smallest(nums2, n) - smallest(nums1, n);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 4, n = 1000000;
    int64_t seed = 3131;
    int64_t *nums1[4], *nums2[4];
    for (int64_t p = 0; p < count; p++) {
        nums1[p] = malloc(n * sizeof(int64_t));
        nums2[p] = malloc(n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) nums1[p][i] = next_random(&seed) % 1001;
        int64_t x = next_random(&seed) % 1001 - 500;
        for (int64_t i = 0; i < n; i++) nums2[p][i] = nums1[p][n - 1 - i] + x;
    }
    int64_t check = 0;
    for (int r = 0; r < 25; r++)
        for (int64_t p = 0; p < count; p++)
            check = ((check * 31 + added_integer(nums1[p], nums2[p], n)) % 1000000007 + 1000000007) % 1000000007;
    printf("%lld pairs of %lld values, 25 rounds: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t p = 0; p < count; p++) { free(nums1[p]); free(nums2[p]); }
    return 0;
}

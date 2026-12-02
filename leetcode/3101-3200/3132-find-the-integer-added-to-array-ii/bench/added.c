// LeetCode #3132 -- the ★ arm in C: both sorted, the candidates
// b[0] - a[i] tried from i = 2 down, each checked in one two-pointer walk.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *p, const void *q) {
    int64_t a = *(const int64_t *)p, b = *(const int64_t *)q;
    return (a > b) - (a < b);
}

static int fits(const int64_t *a, int64_t n, const int64_t *b, int64_t m, int64_t x) {
    int64_t j = 0, skipped = 0;
    for (int64_t i = 0; i < n; i++) {
        if (j < m && a[i] + x == b[j]) {
            j++;
        } else if (++skipped > 2) {
            return 0;
        }
    }
    return j == m;
}

static int64_t minimum_added_integer(const int64_t *nums1, int64_t n, const int64_t *nums2, int64_t m) {
    int64_t *a = malloc(n * sizeof(int64_t)), *b = malloc(m * sizeof(int64_t));
    memcpy(a, nums1, n * sizeof(int64_t));
    memcpy(b, nums2, m * sizeof(int64_t));
    qsort(a, n, sizeof(int64_t), cmp);
    qsort(b, m, sizeof(int64_t), cmp);
    int64_t answer = 0;
    int found = 0;
    for (int i = 2; i >= 0 && !found; i--) {
        int64_t x = b[0] - a[i];
        if (fits(a, n, b, m, x)) { answer = x; found = 1; }
    }
    free(a);
    free(b);
    if (!found) { fprintf(stderr, "no x fits\n"); exit(1); }
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 3, n = 1000000;
    int64_t seed = 3132;
    int64_t *nums1[3], *nums2[3];
    for (int64_t p = 0; p < count; p++) {
        nums1[p] = malloc(n * sizeof(int64_t));
        nums2[p] = malloc((n - 2) * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) nums1[p][i] = next_random(&seed) % 1001;
        int64_t first = next_random(&seed) % n;
        int64_t second = (first + 1 + next_random(&seed) % (n - 1)) % n;
        int64_t x = next_random(&seed) % 1001 - 500;
        int64_t k = 0;
        for (int64_t i = n - 1; i >= 0; i--)
            if (i != first && i != second) nums2[p][k++] = nums1[p][i] + x;
    }
    int64_t check = 0;
    for (int r = 0; r < 2; r++)
        for (int64_t p = 0; p < count; p++)
            check = ((check * 31 + minimum_added_integer(nums1[p], n, nums2[p], n - 2)) % 1000000007 + 1000000007) % 1000000007;
    printf("%lld pairs of %lld values, 2 rounds: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t p = 0; p < count; p++) { free(nums1[p]); free(nums2[p]); }
    return 0;
}

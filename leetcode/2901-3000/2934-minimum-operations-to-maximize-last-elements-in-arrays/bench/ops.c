// LeetCode #2934: Minimum Operations to Maximize Last Elements in Arrays
// -- the bench's C mirror (see ops.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2934;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// the swaps that fit every index under `a` and `b`, or -1 when one cannot
static int64_t swaps_under(const int64_t *nums1, const int64_t *nums2, int64_t n, int64_t a, int64_t b) {
    int64_t swaps = 0;
    for (int64_t i = 0; i < n - 1; i++) {
        if (nums1[i] <= a && nums2[i] <= b) continue;
        if (nums2[i] <= a && nums1[i] <= b) swaps++;
        else return -1;
    }
    return swaps;
}

static int64_t min_operations(const int64_t *nums1, const int64_t *nums2, int64_t n) {
    int64_t kept = swaps_under(nums1, nums2, n, nums1[n - 1], nums2[n - 1]);
    int64_t swapped = swaps_under(nums1, nums2, n, nums2[n - 1], nums1[n - 1]);
    if (swapped >= 0) swapped++;
    if (kept >= 0 && swapped >= 0) return kept < swapped ? kept : swapped;
    if (kept >= 0) return kept;
    return swapped;
}

int main(void) {
    enum { COUNT = 4000, ROUNDS = 8, N = 1000 };
    int64_t *first = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *second = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t *a = first + (int64_t)c * N, *b = second + (int64_t)c * N;
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            a[i] = 1 + (hi * 32768 + next_random()) % 999999000;
        }
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            b[i] = 1 + (hi * 32768 + next_random()) % 999999000;
        }
        a[N - 1] = 999999000 + next_random() % 1000;
        b[N - 1] = 999999000 + next_random() % 1000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + min_operations(first + (int64_t)c * N, second + (int64_t)c * N, N) + 1 + round) %
                    1000000007;
    printf("%d pairs of 1000, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(first);
    free(second);
    return 0;
}

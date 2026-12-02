// LeetCode #2541 bench, C: the ★ arm (one pass over the differences)
// over 40 cases of 100000 values, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define N 100000
#define CASES 40

static int64_t seed = 2541;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t min_operations(const int64_t *nums1, const int64_t *nums2, int64_t n, int64_t k) {
    if (k == 0) return memcmp(nums1, nums2, n * sizeof(int64_t)) == 0 ? 0 : -1;
    int64_t up = 0, down = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t d = nums1[i] - nums2[i];
        if (d % k != 0) return -1;
        if (d > 0) {
            down += d / k;
        } else {
            up += -d / k;
        }
    }
    return up == down ? down : -1;
}

int main(void) {
    static int64_t nums1[CASES][N], nums2[CASES][N];
    int64_t ks[CASES];
    for (int c = 0; c < CASES; c++) {
        int64_t k = wide_random() % 100000 + 1;
        ks[c] = k;
        int64_t shift = 0;
        for (int i = 0; i < N; i++) {
            int64_t target = wide_random() % 400000000;
            shift = i % 2 == 0 ? next_random() % 7 - 3 : -shift;
            nums1[c][i] = target + 3 * k + shift * k;
            nums2[c][i] = target + 3 * k;
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t c = (start + i) % CASES;
            check = (check * 131 + min_operations(nums1[c], nums2[c], N, ks[c]) + pass) % 1000000007;
        }
    }
    printf("10 passes over 40 cases of 100000 values: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #3388 bench -- mirrors splits.kara: both conditions read from
// Z-arrays, one for the whole array and one for each suffix nums[i..].
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void z_array(const int64_t *s, int64_t n, int64_t *z) {
    if (n == 0) return;
    z[0] = n;
    int64_t left = 0, right = 0;
    for (int64_t k = 1; k < n; k++) {
        z[k] = 0;
        if (k < right) z[k] = right - k < z[k - left] ? right - k : z[k - left];
        while (k + z[k] < n && s[z[k]] == s[k + z[k]]) z[k]++;
        if (k + z[k] > right) {
            left = k;
            right = k + z[k];
        }
    }
}

static int64_t beautiful_splits(const int64_t *nums, int64_t n) {
    int64_t *whole = malloc((size_t)(n + 1) * sizeof(int64_t));
    int64_t *rest = malloc((size_t)(n + 1) * sizeof(int64_t));
    z_array(nums, n, whole);
    int64_t count = 0;
    for (int64_t i = 1; i < n; i++) {
        z_array(nums + i, n - i, rest);
        for (int64_t j = i + 1; j < n; j++) {
            int64_t len = j - i;
            if ((len >= i && whole[i] >= i) || (n - j >= len && rest[len] >= len)) count++;
        }
    }
    free(whole);
    free(rest);
    return count;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 5000 values, the constraints' most, from 0 to 2, drawn once; then
    // 2 rounds, the r-th setting one value anew and counting again
    int64_t seed = 3388;
    enum { N = 5000 };
    static int64_t nums[N];
    for (int64_t k = 0; k < N; k++) nums[k] = next_random(&seed) % 3;
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 2; r++) {
        nums[r * 7919 % N] = next_random(&seed) % 3;
        int64_t got = beautiful_splits(nums, N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("2 rounds over 5000 values: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

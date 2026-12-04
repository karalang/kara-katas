// LeetCode #3392 bench -- mirrors three.kara: every run of three values,
// kept when twice the sum of the first and third equals the middle one.
#include <stdint.h>
#include <stdio.h>

static int64_t count_subarrays(const int64_t *nums, int64_t n) {
    int64_t count = 0;
    for (int64_t i = 0; i + 2 < n; i++)
        if (2 * (nums[i] + nums[i + 2]) == nums[i + 1]) count++;
    return count;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 100 values, the constraints' most, from -4 to 4 so that triples
    // count often, drawn once; then 800000 rounds, the r-th setting one
    // value afresh and answering
    int64_t seed = 3392;
    enum { N = 100 };
    int64_t nums[N];
    for (int64_t k = 0; k < N; k++) nums[k] = next_random(&seed) % 9 - 4;
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 800000; r++) {
        nums[r * 7919 % N] = next_random(&seed) % 9 - 4;
        int64_t got = count_subarrays(nums, N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("800000 rounds over 100 values: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

// LeetCode #2680: Maximum OR -- benchmark. The ★ arm's answer: the ORs
// of the numbers after each place, then every place tried as the one
// doubled k times with the OR of those before it. The same workload as
// maximum_or.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t maximum_or(const int64_t *nums, int64_t n, int64_t k, int64_t *after) {
    after[n] = 0;
    for (int64_t i = n - 1; i >= 0; i--) {
        after[i] = after[i + 1] | nums[i];
    }
    int64_t before = 0, best = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t c = before | (nums[i] << k) | after[i + 1];
        if (c > best) {
            best = c;
        }
        before |= nums[i];
    }
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 200000;
    int64_t seed = 2680;
    int64_t *nums = malloc(sizeof(int64_t) * n);
    int64_t *after = malloc(sizeof(int64_t) * (n + 1));
    for (int64_t i = 0; i < n; i++) {
        nums[i] = place(&seed, 1048576) + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 500; pass++) {
        for (int j = 0; j < 1000; j++) {
            int64_t i = place(&seed, n);
            nums[i] = place(&seed, 1048576) + 1;
        }
        int64_t k = pass % 15 + 1;
        check = (check * 1009 + maximum_or(nums, n, k, after) % 1000000007 + pass) % 1000000007;
    }
    printf("500 passes over 200000 numbers: checksum %lld\n", (long long)check);
    free(nums);
    free(after);
    return 0;
}

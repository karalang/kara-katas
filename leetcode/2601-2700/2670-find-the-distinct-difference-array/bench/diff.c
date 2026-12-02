// LeetCode #2670: Find the Distinct Difference Array -- the ★ arm in C,
// benched: every count taken first, then a walk forward adding to the
// prefix at a first sight and taking from the suffix at a last; the same
// workload as diff.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void distinct_difference_array(const int64_t *nums, int64_t n, int64_t *diff) {
    int64_t left[51] = {0};
    char seen[51] = {0};
    for (int64_t i = 0; i < n; i++) left[nums[i]]++;
    int64_t suffix = 0;
    for (int v = 0; v < 51; v++)
        if (left[v] > 0) suffix++;
    int64_t prefix = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        if (!seen[x]) {
            seen[x] = 1;
            prefix++;
        }
        if (--left[x] == 0) suffix--;
        diff[i] = prefix - suffix;
    }
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 200000, seed = 2670;
    int64_t *nums = malloc(sizeof(int64_t) * n);
    int64_t *diff = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) nums[i] = next_random(&seed) % 50 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 600; pass++) {
        for (int q = 0; q < 100; q++) {
            int64_t i = place(&seed, n);
            nums[i] = next_random(&seed) % 50 + 1;
        }
        distinct_difference_array(nums, n, diff);
        int64_t total = 0;
        for (int64_t j = 0; j < n; j++) total += diff[j];
        check = (check * 1009 + total + 10000000 + pass) % 1000000007;
        for (int64_t j = 0; j < n; j += 1000) check = (check * 31 + diff[j] + 100) % 1000000007;
    }
    printf("600 passes over 200000 numbers: checksum %lld\n", (long long)check);
    free(nums);
    free(diff);
    return 0;
}

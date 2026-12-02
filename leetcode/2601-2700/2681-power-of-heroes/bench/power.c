// LeetCode #2681: Power of Heroes -- benchmark. The ★ arm's sum: the
// strengths sorted, and one pass carrying the sum of the weakest that
// each strength can end, doubled at each step. The same workload as
// power.kara; qsort sorts the copy.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t sum_of_power(const int64_t *nums, int64_t n, int64_t *sorted) {
    memcpy(sorted, nums, sizeof(int64_t) * n);
    qsort(sorted, n, sizeof(int64_t), cmp);
    int64_t total = 0, s = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = sorted[i];
        total = (total + x * x % MOD * ((x + s) % MOD)) % MOD;
        s = (2 * s + x) % MOD;
    }
    return total;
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
    int64_t seed = 2681;
    int64_t *nums = malloc(sizeof(int64_t) * n);
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        nums[i] = place(&seed, 1000000000) + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int j = 0; j < 1000; j++) {
            int64_t i = place(&seed, n);
            nums[i] = place(&seed, 1000000000) + 1;
        }
        check = (check * 1009 + sum_of_power(nums, n, sorted) + pass) % MOD;
    }
    printf("40 passes over 200000 strengths: checksum %lld\n", (long long)check);
    free(nums);
    free(sorted);
    return 0;
}

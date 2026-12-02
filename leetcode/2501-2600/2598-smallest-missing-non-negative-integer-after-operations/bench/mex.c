// LeetCode #2598: Smallest Missing Non-negative Integer After Operations
// -- the ★ arm in C, benched: the same walk and the same workload as
// mex.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find_smallest_integer(const int64_t *nums, int64_t n, int64_t value) {
    int64_t *count = calloc(value, sizeof *count);
    for (int64_t i = 0; i < n; i++) count[((nums[i] % value) + value) % value]++;
    int64_t m = 0;
    while (count[m % value] > 0) {
        count[m % value]--;
        m++;
    }
    free(count);
    return m;
}

static int64_t seed = 2598;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    int64_t lo = next_random();
    return hi * 32768 + lo;
}

int main(void) {
    static int64_t nums[100000];
    for (int i = 0; i < 100000; i++) nums[i] = wide() % 2000000001 - 1000000000;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 1500; pass++) {
        for (int j = 0; j < 100; j++) {
            int64_t i = wide() % 100000;
            nums[i] = wide() % 2000000001 - 1000000000;
        }
        int64_t value = next_random() % 1000 + 1;
        check = (check * 31 + find_smallest_integer(nums, 100000, value) + pass) % 1000000007;
    }
    printf("1500 passes over 100000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

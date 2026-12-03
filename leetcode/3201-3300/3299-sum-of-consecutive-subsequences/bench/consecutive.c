// LeetCode #3299 -- the bench, in C, the same as consecutive.kara: for
// each direction, how many runs so far end at each value and the sum of
// their values; a new x extends every run ending at x - step and starts
// one of its own, and the single values, runs both ways, are taken off
// once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static int64_t get_sum(const int64_t *nums, int64_t n) {
    int64_t top = nums[0];
    for (int64_t i = 1; i < n; i++) {
        if (nums[i] > top) {
            top = nums[i];
        }
    }
    int64_t total = 0;
    const int64_t steps[2] = {1, -1};
    int64_t *count = malloc((top + 2) * sizeof(int64_t));
    int64_t *sum = malloc((top + 2) * sizeof(int64_t));
    for (int s = 0; s < 2; s++) {
        int64_t step = steps[s];
        for (int64_t v = 0; v < top + 2; v++) {
            count[v] = 0;
            sum[v] = 0;
        }
        for (int64_t i = 0; i < n; i++) {
            int64_t x = nums[i];
            int64_t runs = (count[x - step] + 1) % MOD;
            int64_t value = (sum[x - step] + x * runs) % MOD;
            count[x] = (count[x] + runs) % MOD;
            sum[x] = (sum[x] + value) % MOD;
            total = (total + value) % MOD;
        }
    }
    free(count);
    free(sum);
    for (int64_t i = 0; i < n; i++) {
        total = (total - nums[i] % MOD + MOD) % MOD;
    }
    return total;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 30 arrays of 100000 values, the constraints' most, from 1 to 1000,
    // all drawn before any is answered
    seed = 3299;
    int64_t *cases[30];
    for (int c = 0; c < 30; c++) {
        cases[c] = malloc(100000 * sizeof(int64_t));
        for (int i = 0; i < 100000; i++) {
            cases[c][i] = 1 + next_random() % 1000;
        }
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 30; c++) {
        int64_t value = get_sum(cases[c], 100000);
        total += value;
        check = (check * 31 + value) % 1000000007;
    }
    printf("30 arrays of 100000 values: value sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int c = 0; c < 30; c++) {
        free(cases[c]);
    }
    return 0;
}

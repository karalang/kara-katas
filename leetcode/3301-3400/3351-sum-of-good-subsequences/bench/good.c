// LeetCode #3351 -- the bench in C, the ★ arm: count and total of the good
// subsequences ending in each value, a value `v` at index `v + 1`; `x`
// adds `c = count[x - 1] + count[x + 1] + 1` of them, summing to
// `total[x - 1] + total[x + 1] + x * c`.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define ARRAYS 60
#define N 100000

static int64_t sum_of_good_subsequences(const int64_t *nums, int64_t n) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > top) top = nums[i];
    int64_t *count = calloc(top + 3, sizeof(int64_t));
    int64_t *total = calloc(top + 3, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i], at = x + 1;
        int64_t c = (count[at - 1] + count[at + 1] + 1) % MOD;
        int64_t s = (total[at - 1] + total[at + 1] + x * c) % MOD;
        count[at] = (count[at] + c) % MOD;
        total[at] = (total[at] + s) % MOD;
    }
    int64_t sum = 0;
    for (int64_t v = 0; v < top + 3; v++) sum = (sum + total[v]) % MOD;
    free(count);
    free(total);
    return sum;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 60 arrays of 100000 values, the constraints' most, all drawn before
    // any is answered: walks that step up or down by 1 and stay in 0 to
    // 10^5, from a start drawn up to 10^5
    int64_t seed = 3351;
    int64_t *arrays = malloc(sizeof(int64_t) * ARRAYS * N);
    for (int a = 0; a < ARRAYS; a++) {
        int64_t *nums = arrays + (int64_t)a * N;
        nums[0] = next_random(&seed) * 3 % 100001;
        for (int i = 1; i < N; i++) {
            int64_t step = next_random(&seed) % 2 == 0 ? 1 : -1;
            int64_t v = nums[i - 1] + step;
            nums[i] = v < 0 ? 0 : (v > 100000 ? 100000 : v);
        }
    }
    int64_t total = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        int64_t s = sum_of_good_subsequences(arrays + (int64_t)a * N, N);
        total += s;
        check = (check * 31 + s) % 1000000007;
    }
    printf("%d arrays of 100000 values: sum %lld, checksum %lld\n", ARRAYS, (long long)total, (long long)check);
    free(arrays);
    return 0;
}

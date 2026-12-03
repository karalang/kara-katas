// LeetCode #3250 -- dp[j] counts the ways to fill the pair up to i with
// arr1[i] = j. arr1 never falls, so arr1[i - 1] <= j; arr2 never
// rises, so nums[i - 1] - arr1[i - 1] >= nums[i] - j, that is arr1[i -
// 1] <= j - nums[i] + nums[i - 1]. Both bounds make each new dp[j] a
// prefix sum of the last row, taken from a running total. O(n m) for m
// the largest value

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define ARRAYS 300
#define LEN 2000

static int64_t seed = 3250;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t count_of_pairs(const int64_t *nums, int64_t n) {
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > m) m = nums[i];
    // the first value: arr1[0] anything from 0 to nums[0]
    int64_t *dp = malloc(sizeof(int64_t) * (m + 1));
    for (int64_t j = 0; j <= m; j++) dp[j] = j <= nums[0] ? 1 : 0;
    for (int64_t i = 1; i < n; i++) {
        int64_t *prefix = calloc(m + 2, sizeof(int64_t));
        for (int64_t j = 0; j <= m; j++) prefix[j + 1] = (prefix[j] + dp[j]) % MOD;
        int64_t rise = nums[i] - nums[i - 1];
        if (rise < 0) rise = 0;
        for (int64_t j = 0; j <= m; j++) {
            // arr1[i - 1] runs from 0 to j - rise, and j may not pass nums[i]
            dp[j] = (j > nums[i] || j < rise) ? 0 : prefix[j - rise + 1];
        }
        free(prefix);
    }
    int64_t total = 0;
    for (int64_t j = 0; j <= m; j++) total = (total + dp[j]) % MOD;
    free(dp);
    return total;
}

int main(void) {
    // 300 arrays of 2000 values from 1 to 50, the constraints' most, each
    // starting at 50 and falling by one at random about every 50 steps,
    // never below 1, so that no array is without pairs; all drawn before
    // any is counted
    int64_t *arrays[ARRAYS];
    for (int a = 0; a < ARRAYS; a++) {
        arrays[a] = malloc(sizeof(int64_t) * LEN);
        arrays[a][0] = 50;
        for (int64_t i = 1; i < LEN; i++) {
            int64_t v = arrays[a][i - 1] - (next_random() % 50 == 0 ? 1 : 0);
            arrays[a][i] = v < 1 ? 1 : v;
        }
    }
    int64_t total = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        int64_t ways = count_of_pairs(arrays[a], LEN);
        total = (total + ways) % MOD;
        check = (check * 31 + ways) % MOD;
        free(arrays[a]);
    }
    printf("300 arrays of 2000 values: ways sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

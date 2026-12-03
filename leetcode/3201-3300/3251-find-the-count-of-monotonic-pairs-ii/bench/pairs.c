// LeetCode #3251 -- one row of counts by the value of arr1[i], updated
// in place. arr1 may not fall and arr2 may not rise, which together say
// arr1[i - 1] <= arr1[i] - rise for rise the larger of nums[i] -
// nums[i - 1] and 0. The row is first turned into its running sums,
// then each entry takes the sum `rise` places back, walking down so
// that every sum read is still unwritten. O(n m) for m the largest
// value, and no second row

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define ARRAYS 16
#define LEN 2000

static int64_t seed = 3251;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t count_of_pairs(const int64_t *nums, int64_t n) {
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > m) m = nums[i];
    int64_t *dp = malloc(sizeof(int64_t) * (m + 1));
    for (int64_t j = 0; j <= m; j++) dp[j] = j <= nums[0] ? 1 : 0;
    for (int64_t i = 1; i < n; i++) {
        for (int64_t j = 1; j <= m; j++) dp[j] = (dp[j] + dp[j - 1]) % MOD;
        int64_t rise = nums[i] - nums[i - 1];
        if (rise < 0) rise = 0;
        for (int64_t j = m; j >= 0; j--) dp[j] = (j > nums[i] || j < rise) ? 0 : dp[j - rise];
    }
    int64_t total = 0;
    for (int64_t j = 0; j <= m; j++) total = (total + dp[j]) % MOD;
    free(dp);
    return total;
}

int main(void) {
    // 16 arrays of 2000 values from 1 to 1000, the constraints' most,
    // each starting at 1000 and falling by one at random about every 3
    // steps, never below 1, so that no count is 0; all drawn before any
    // is counted
    int64_t *arrays[ARRAYS];
    for (int a = 0; a < ARRAYS; a++) {
        arrays[a] = malloc(sizeof(int64_t) * LEN);
        arrays[a][0] = 1000;
        for (int64_t i = 1; i < LEN; i++) {
            int64_t v = arrays[a][i - 1] - (next_random() % 3 == 0 ? 1 : 0);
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
    printf("16 arrays of 2000 values: ways sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

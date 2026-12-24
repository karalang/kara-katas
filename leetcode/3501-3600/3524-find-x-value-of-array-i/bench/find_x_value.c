// LeetCode #3524 bench -- C: the star arm
// (remainder DP over subarrays ending at
// the current position) on 100 arrays of
// length 100000 (the constraint maximum)
// with k = 5 and values in 1..=20 from
// the LCG (seed 3524). Generation is
// inside the timed region. The checksum
// folds in each array's answer entries,
// in remainder order.
#include <stdio.h>

#define N 100000
#define K 5

static long long nums[N];

static void find_x_value(long long result[K]) {
    long long dp[K] = {0};
    long long ndp[K] = {0};
    for (int r = 0; r < K; r++)
        result[r] = 0;
    for (int i = 0; i < N; i++) {
        long long v = nums[i] % K;
        for (int r = 0; r < K; r++)
            ndp[r] = 0;
        ndp[v] += 1;
        for (int r = 0; r < K; r++)
            ndp[(r * v) % K] += dp[r];
        for (int r = 0; r < K; r++) {
            result[r] += ndp[r];
            dp[r] = ndp[r];
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3524;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 20;
        long long ans[K];
        find_x_value(ans);
        for (int r = 0; r < K; r++)
            check = (check * 131 + ans[r]) % 1000000007;
    }
    printf("100 arrays: checksum %lld\n", check);
    return 0;
}

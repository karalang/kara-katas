// LeetCode #3409 bench -- C: the star arm (DP by value
// and difference with a suffix maximum over the
// difference, dp[v][d] the longest valid subsequence
// ending at a seen v with last difference at least d,
// stored flat as dp[v * 300 + d]) on 8 queries from the
// LCG, each of length 10000 with values in 1..300, so
// every call sweeps 10000 * 300 difference states. The
// checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static long long longest_subsequence(const long long *nums, long long n) {
    long long *dp = calloc(301 * 300, sizeof(long long));
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        long long x = nums[i];
        long long suffix = 0;
        for (long long d = 299; d >= 0; d--) {
            long long best = 0;
            if (x - d >= 1 && dp[(x - d) * 300 + d] > best) {
                best = dp[(x - d) * 300 + d];
            }
            if (x + d <= 300 && dp[(x + d) * 300 + d] > best) {
                best = dp[(x + d) * 300 + d];
            }
            long long cur = best > 0 ? best + 1 : 0;
            if (cur > suffix) {
                suffix = cur;
            }
            long long val = suffix > 1 ? suffix : 1;
            if (val > dp[x * 300 + d]) {
                dp[x * 300 + d] = val;
            }
        }
        if (suffix > ans) {
            ans = suffix;
        }
        if (ans < 1) {
            ans = 1;
        }
    }
    free(dp);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3409;
    long long check = 0;
    long long *nums = malloc(10000 * sizeof(long long));
    for (int q = 0; q < 8; q++) {
        for (int i = 0; i < 10000; i++) {
            nums[i] = 1 + next_random(&seed) % 300;
        }
        check = (check * 131 + longest_subsequence(nums, 10000)) % 1000000007;
    }
    free(nums);
    printf("8 queries: checksum %lld\n", check);
    return 0;
}

/* Bench for LeetCode #3722: the star
 * arm on 300 cases generated in the
 * loop, each 1000 values in -10..10,
 * then m in 1..3 and k in 1..20, from
 * the LCG seeded 3722 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * runs the prefix-sum DP over segment
 * count with a running best of
 * prev[s] - prefix[s]; generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * ((check * 131 + ans) % 1000000007 +
 * 1000000007) % 1000000007 and prints
 * "300 cases: checksum N". */

#include <stdio.h>

#define N 1000
#define NEG (-400000000000000LL)

static long long prefix[N + 1];
static long long prev_dp[N + 1];
static long long cur_dp[N + 1];

static long long sum_of_k_subarrays(
        long long *nums, long long k,
        long long m) {
    prefix[0] = 0;
    for (int i = 0; i < N; i++)
        prefix[i + 1] = prefix[i] + nums[i];
    for (int i = 0; i <= N; i++)
        prev_dp[i] = 0;
    for (long long t = 0; t < k; t++) {
        long long best = NEG;
        for (int i = 0; i <= N; i++) {
            cur_dp[i] = NEG;
            if (i >= m) {
                long long s = i - m;
                if (prev_dp[s] != NEG) {
                    long long cand =
                        prev_dp[s] - prefix[s];
                    if (cand > best)
                        best = cand;
                }
            }
            if (i > 0)
                cur_dp[i] = cur_dp[i - 1];
            if (best != NEG) {
                long long cand =
                    prefix[i] + best;
                if (cand > cur_dp[i])
                    cur_dp[i] = cand;
            }
        }
        for (int i = 0; i <= N; i++)
            prev_dp[i] = cur_dp[i];
    }
    return prev_dp[N];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3722;
    long long check = 0;
    long long nums[N];
    for (int c = 0; c < 300; c++) {
        for (int t = 0; t < N; t++)
            nums[t] =
                next_random(&seed) % 21 - 10;
        long long m =
            1 + next_random(&seed) % 3;
        long long k =
            1 + next_random(&seed) % 20;
        check = ((check * 131
            + sum_of_k_subarrays(nums, k, m))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("300 cases: checksum %lld\n", check);
    return 0;
}

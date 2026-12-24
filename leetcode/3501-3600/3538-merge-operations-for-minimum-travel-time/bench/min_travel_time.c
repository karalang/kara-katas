// LeetCode #3538 bench -- C: the star
// arm (iterative DP over kept signs,
// flat dp[a][sz][used] table) on 2000
// pre-generated cases of n = 50,
// k = 10. Each case is drawn from the
// LCG (seed 3538): 49 gaps in
// 1..=2000, then 50 times in 1..=2
// (so sum(time) <= 100). All 2000
// cases are generated first into flat
// arrays, then solved; generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + ans) % 1000000007.
#include <stdio.h>

#define CASES 2000
#define N 50
#define K 10
#define W (K + 1)

static long long position[CASES][N];
static long long time_[CASES][N];
static long long dp[N * W * W];

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long min_travel_time(int c) {
    const long long inf = 1000000000000LL;
    long long pref[N + 1];
    pref[0] = 0;
    for (int i = 0; i < N; i++)
        pref[i + 1] = pref[i] + time_[c][i];
    for (int i = 0; i < N * W * W; i++)
        dp[i] = inf;
    dp[0] = 0;
    for (int a = 0; a < N - 1; a++) {
        int sz_max = a < K ? a : K;
        for (int sz = 0; sz <= sz_max; sz++) {
            long long rate = pref[a + 1] - pref[a - sz];
            for (int used = sz; used <= K; used++) {
                long long cur = dp[(a * W + sz) * W + used];
                if (cur != inf) {
                    int b_max = a + 2 + (K - used);
                    if (b_max > N)
                        b_max = N;
                    for (int b = a + 1; b < b_max; b++) {
                        int gap = b - a - 1;
                        int idx =
                            (b * W + gap) * W + used + gap;
                        long long value = cur + rate
                            * (position[c][b]
                               - position[c][a]);
                        if (value < dp[idx])
                            dp[idx] = value;
                    }
                }
            }
        }
    }
    long long ans = inf;
    for (int sz = 0; sz <= K; sz++) {
        long long value = dp[((N - 1) * W + sz) * W + K];
        if (value < ans)
            ans = value;
    }
    return ans;
}

int main(void) {
    long long seed = 3538;
    for (int c = 0; c < CASES; c++) {
        position[c][0] = 0;
        for (int i = 1; i < N; i++)
            position[c][i] = position[c][i - 1]
                + 1 + next_random(&seed) % 2000;
        for (int i = 0; i < N; i++)
            time_[c][i] = 1 + next_random(&seed) % 2;
    }
    long long check = 0;
    for (int c = 0; c < CASES; c++) {
        long long ans = min_travel_time(c);
        check = (check * 131 + ans) % 1000000007;
    }
    printf("2000 cases: checksum %lld\n", check);
    return 0;
}

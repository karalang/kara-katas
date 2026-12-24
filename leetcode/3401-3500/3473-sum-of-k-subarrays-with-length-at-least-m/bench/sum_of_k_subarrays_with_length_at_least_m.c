// LeetCode #3473 bench -- C: the star arm (rolling DP
// over prefix sums, one layer per subarray, a running
// maximum of prev[p] - prefix[p]) on 10 random arrays
// of n = 20000 from the LCG, values in -10..10, scaled
// beyond the n <= 2000 constraint so the work is
// measurable, with k = 10 and m cycling 1, 2, 3 by
// case index. The checksum folds in each answer,
// negative answers folded back into range.
#include <stdio.h>

#define N 20000

static long long max_sum(const long long *nums, long long k, long long m) {
    static long long prefix[N + 1];
    static long long prev[N + 1];
    static long long cur[N + 1];
    const long long neg = -1000000000000000LL;
    prefix[0] = 0;
    for (int i = 0; i < N; i++) prefix[i + 1] = prefix[i] + nums[i];
    for (int i = 0; i <= N; i++) prev[i] = 0;
    for (long long t = 1; t <= k; t++) {
        long long best = neg;
        for (int i = 0; i <= N; i++) {
            cur[i] = neg;
            if (i >= m && prev[i - m] > neg / 2) {
                long long cand = prev[i - m] - prefix[i - m];
                if (cand > best) best = cand;
            }
            if (best > neg / 2) cur[i] = prefix[i] + best;
            if (i > 0 && cur[i - 1] > cur[i]) cur[i] = cur[i - 1];
        }
        for (int i = 0; i <= N; i++) prev[i] = cur[i];
    }
    return prev[N];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums[N];
    long long seed = 3473;
    long long check = 0;
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = next_random(&seed) % 21 - 10;
        long long got = max_sum(nums, 10, 1 + c % 3);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    printf("10 random cases: checksum %lld\n", check);
    return 0;
}

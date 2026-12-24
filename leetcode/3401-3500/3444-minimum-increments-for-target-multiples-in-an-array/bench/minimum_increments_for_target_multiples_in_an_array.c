// LeetCode #3444 bench -- C: the star arm (subset
// lcm costs, bitmask DP over covered-target masks,
// one element at a time, in-place in
// decreasing-popcount mask order) on 40 random
// cases from the LCG: 1500..2500 elements of
// 1..10000 and 4 targets of 1000..10000. The
// checksum folds in each case's answer. Generation
// is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

#define INF 1000000000LL

static long long gcd_ll(long long a, long long b) {
    while (b != 0) {
        long long r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static long long popcount_ll(long long mask) {
    long long bits = 0;
    while (mask != 0) {
        bits += mask & 1;
        mask >>= 1;
    }
    return bits;
}

static long long minimum_increments(const long long *nums, long long n,
                                    const long long *target, long long m) {
    long long bound = 0;
    for (long long j = 0; j < m; j++) bound += target[j] - 1;
    long long biggest = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] > biggest) biggest = nums[i];
    }
    long long limit = bound + biggest + 1;
    long long size = 1LL << m;
    long long lcms[16];
    for (long long mask = 0; mask < size; mask++) lcms[mask] = 1;
    for (long long mask = 1; mask < size; mask++) {
        long long l = 1;
        int capped = 0;
        for (long long j = 0; j < m; j++) {
            if (mask >> j & 1) {
                long long t = target[j];
                long long q = l / gcd_ll(l, t);
                if (q > limit / t) {
                    capped = 1;
                } else {
                    l = q * t;
                }
            }
        }
        lcms[mask] = capped ? limit + 1 : l;
    }
    long long full = size - 1;
    long long order[16];
    long long order_len = 0;
    for (long long pc = m; pc >= 0; pc--) {
        for (long long mask = 0; mask <= full; mask++) {
            if (popcount_ll(mask) == pc) order[order_len++] = mask;
        }
    }
    long long dp[16];
    for (long long mask = 0; mask <= full; mask++) dp[mask] = INF;
    dp[0] = 0;
    for (long long i = 0; i < n; i++) {
        if (dp[full] == 0) break;
        long long x = nums[i];
        long long costs[16];
        for (long long mask = 0; mask <= full; mask++) costs[mask] = INF;
        for (long long mask = 1; mask <= full; mask++) {
            long long l = lcms[mask];
            if (x == 0) {
                costs[mask] = 0;
            } else if (l <= limit) {
                costs[mask] = (l - x % l) % l;
            }
        }
        for (long long o = 0; o < order_len; o++) {
            long long mask = order[o];
            long long base = dp[mask];
            if (base < INF) {
                long long rem = full ^ mask;
                long long sub = rem;
                while (sub != 0) {
                    long long c = costs[sub];
                    if (c < INF && base + c < dp[mask | sub]) {
                        dp[mask | sub] = base + c;
                    }
                    sub = (sub - 1) & rem;
                }
            }
        }
    }
    return dp[full];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3444;
    long long check = 0;
    long long *nums = malloc(2500 * sizeof(long long));
    long long target[4];
    for (int c = 0; c < 40; c++) {
        long long n = 1500 + next_random(&seed) % 1001;
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 10000;
        }
        for (int j = 0; j < 4; j++) {
            target[j] = 1000 + next_random(&seed) % 9001;
        }
        check = (check * 131 + minimum_increments(nums, n, target, 4)) %
                1000000007LL;
    }
    free(nums);
    printf("40 queries: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2403 bench -- C: the star arm (bottom-up DP over
   the killed set, gain = 1 + popcount(mask)) on 200 random cases from the LCG, 12 monsters each, powers 1..1000000.
   The dp table is a fixed static array where the others
   allocate a vector per case. */
#include <stdio.h>

static long long dp[1 << 12];

static long long minimum_time(const long long *power, long long n) {
    long long states = 1 << n;
    for (long long mask = 0; mask < states; mask++) dp[mask] = (1LL << 62);
    dp[0] = 0;
    for (long long mask = 0; mask < states; mask++) {
        long long gain = __builtin_popcountll((unsigned long long)mask) + 1;
        for (long long i = 0; i < n; i++) {
            if ((mask & (1LL << i)) == 0) {
                long long wait = (power[i] + gain - 1) / gain;
                long long next = mask | (1LL << i);
                if (dp[mask] + wait < dp[next]) dp[next] = dp[mask] + wait;
            }
        }
    }
    return dp[states - 1];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2403;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        long long power[12];
        for (int i = 0; i < 12; i++)
            power[i] = 1 + next_random(&seed) % 1000000;
        long long got = minimum_time(power, 12);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}

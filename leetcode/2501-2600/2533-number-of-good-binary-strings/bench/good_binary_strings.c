/* LeetCode #2533 bench -- C: the star arm (rolling ring
   of counts) on 30 random cases from the LCG: max_length
   50000..82767, min_length half of that plus up to 1023,
   both group sizes 1..64. The ring lives in a fixed
   buffer where the others allocate a vector per case. */
#include <stdio.h>
#include <string.h>

#define MOD 1000000007LL

static long long good_binary_strings(long long min_length, long long max_length,
                                     long long one_group, long long zero_group) {
    if (min_length < 1 || max_length < min_length || one_group < 1 || zero_group < 1) {
        return 0;
    }
    long long w = (one_group > zero_group ? one_group : zero_group) + 1;
    static long long dp[100001];
    memset(dp, 0, sizeof(long long) * (size_t)w);
    long long ans = 0;
    for (long long i = 0; i <= max_length; i++) {
        long long ways = 0;
        if (i == 0) {
            ways = 1;
        } else {
            if (i >= one_group) {
                ways += dp[(i - one_group) % w];
            }
            if (i >= zero_group) {
                ways += dp[(i - zero_group) % w];
            }
            ways %= MOD;
        }
        dp[i % w] = ways;
        if (i >= min_length) {
            ans = (ans + ways) % MOD;
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2533;
    long long check = 0;
    for (int c = 0; c < 30; c++) {
        long long max_length = 50000 + next_random(&seed) % 32768;
        long long min_length = max_length / 2 + next_random(&seed) % 1024;
        long long one_group = 1 + next_random(&seed) % 64;
        long long zero_group = 1 + next_random(&seed) % 64;
        long long got = good_binary_strings(min_length, max_length, one_group, zero_group);
        check = (check * 131 + got) % MOD;
    }
    printf("30 random cases: checksum %lld\n", check);
    return 0;
}

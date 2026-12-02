// Mirror of ways.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long number_of_ways(long long n) {
    long long *ways = calloc(n + 1, sizeof(long long));
    ways[0] = 1;
    const long long coins[3] = {1, 2, 6};
    for (int c = 0; c < 3; c++) {
        long long coin = coins[c];
        for (long long sum = coin; sum <= n; sum++) {
            ways[sum] = (ways[sum] + ways[sum - coin]) % MOD;
        }
    }
    long long answer = ways[n];
    for (long long fours = 1; fours <= 2; fours++) {
        if (n >= 4 * fours) answer = (answer + ways[n - 4 * fours]) % MOD;
    }
    free(ways);
    return answer;
}

int main(void) {
    long long seed = 3183;
    long long sums[240];
    for (int i = 0; i < 240; i++) sums[i] = 90000 + next_random(&seed) % 10001;
    long long total = 0, check = 0;
    for (int i = 0; i < 240; i++) {
        long long ways = number_of_ways(sums[i]);
        total = (total + ways) % MOD;
        check = (check * 31 + ways) % MOD;
    }
    printf("240 sums from 90000 to 100000: ways sum %lld, checksum %lld\n", total, check);
    return 0;
}

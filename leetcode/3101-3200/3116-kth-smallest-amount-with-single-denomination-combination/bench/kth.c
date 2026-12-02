// LeetCode #3116 bench -- the ★ arm: binary search on the amount, the
// reachable amounts up to x counted by inclusion-exclusion over the
// subsets of denominations, each subset's lcm built from the subset
// without its lowest bit.
#include <stdio.h>
#include <stdlib.h>

static long long gcd(long long a, long long b) { return b == 0 ? a : gcd(b, a % b); }

static long long find_kth_smallest(const long long *coins, int m, long long k, long long *lcm, long long *sign) {
    lcm[0] = 1;
    sign[0] = -1;
    long long smallest = coins[0];
    for (int i = 1; i < m; i++)
        if (coins[i] < smallest) smallest = coins[i];
    for (long mask = 1; mask < (1L << m); mask++) {
        long low = mask & -mask;
        long rest = mask ^ low;
        long long c = coins[__builtin_ctzl(low)];
        lcm[mask] = lcm[rest] / gcd(lcm[rest], c) * c;
        sign[mask] = -sign[rest];
    }
    long long lo = 1, hi = smallest * k;
    while (lo < hi) {
        long long middle = lo + (hi - lo) / 2;
        long long reach = 0;
        for (long mask = 1; mask < (1L << m); mask++) reach += sign[mask] * (middle / lcm[mask]);
        if (reach >= k) hi = middle;
        else lo = middle + 1;
    }
    return lo;
}

static long long seed = 3116;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 6000, m = 8;
    // 8 different denominations from 1 to 25, k up to 2 * 10^9
    long long *coins = malloc(sizeof(long long) * count * m);
    long long *ks = malloc(sizeof(long long) * count);
    for (int c = 0; c < count; c++) {
        long long *set = coins + (long)c * m;
        int have = 0;
        while (have < m) {
            long long v = 1 + next_random() % 25;
            int seen = 0;
            for (int i = 0; i < have; i++)
                if (set[i] == v) seen = 1;
            if (!seen) set[have++] = v;
        }
        long long high = next_random();
        long long low = next_random();
        ks[c] = 1 + (high * 65536 + low) % 2000000000;
    }
    long long *lcm = malloc(sizeof(long long) << m);
    long long *sign = malloc(sizeof(long long) << m);
    long long check = 0;
    for (int c = 0; c < count; c++) check = (check * 31 + find_kth_smallest(coins + (long)c * m, m, ks[c], lcm, sign)) % 1000000007;
    printf("%d sets of %d denominations: checksum %lld\n", count, m, check);
    free(sign); free(lcm); free(ks); free(coins);
    return 0;
}

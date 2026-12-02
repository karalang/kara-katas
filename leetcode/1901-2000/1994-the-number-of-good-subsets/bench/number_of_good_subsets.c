// LeetCode #1994: The Number of Good Subsets -- bench, the ★ arm in C
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
static const long long PRIMES[10] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29};

static long long prime_mask(long long v) {
    long long mask = 0, x = v;
    for (int i = 0; i < 10; i++) {
        long long p = PRIMES[i];
        if (x % p == 0) {
            x /= p;
            if (x % p == 0) return -1;
            mask |= 1LL << i;
        }
    }
    return mask;
}

static long long number_of_good_subsets(const long long *nums, int n) {
    long long count[31];
    memset(count, 0, sizeof count);
    for (int i = 0; i < n; i++) count[nums[i]]++;
    long long *ways = calloc(1024, sizeof(long long));
    ways[0] = 1;
    for (int v = 2; v < 31; v++) {
        long long m = prime_mask(v);
        if (count[v] == 0 || m < 0) continue;
        for (int mask = 1023; mask >= 0; mask--) {
            if ((mask & m) == 0) {
                ways[mask | m] = (ways[mask | m] + ways[mask] * count[v]) % MOD;
            }
        }
    }
    long long total = 0;
    for (int mask = 1; mask < 1024; mask++) total = (total + ways[mask]) % MOD;
    for (long long k = 0; k < count[1]; k++) total = total * 2 % MOD;
    free(ways);
    return total;
}

static long long seed = 1994;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long lists[10][20000];

int main(void) {
    for (int t = 0; t < 10; t++)
        for (int i = 0; i < 20000; i++) lists[t][i] = 1 + next_random() % 30;
    long long check = 0;
    for (int r = 0; r < 2000; r++) {
        check = (check * 31 + number_of_good_subsets(lists[check % 10], 20000)) % 1000000007;
    }
    printf("2000 calls: checksum %lld\n", check);
    return 0;
}

// LeetCode #3082 bench -- the ★ arm: each value out of both, in the
// outer subsequence only, or in both; ways[s] over the inner sums
// doubles and takes in the ways that reach s with the value.
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long sum_of_power(const long long *nums, int n, long long k, long long *ways) {
    const long long modulus = 1000000007;
    for (long long s = 0; s <= k; s++) ways[s] = 0;
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        long long x = nums[i];
        for (long long s = k; s >= 0; s--) {
            long long with = s >= x ? ways[s - x] : 0;
            ways[s] = (2 * ways[s] + with) % modulus;
        }
    }
    return ways[k];
}

int main(void) {
    int count = 500, size = 100, rounds = 10;
    long long k = 100;
    long long seed = 3082;
    long long *cases = malloc(sizeof(long long) * count * size);
    long long *ways = malloc(sizeof(long long) * (k + 1));
    for (int c = 0; c < count; c++)
        for (int i = 0; i < size; i++) cases[(long long)c * size + i] = 1 + next_random(&seed) % 60;
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + sum_of_power(cases + (long long)c * size, size, k, ways) + round) % 1000000007;
    printf("%d arrays of %d values up to 60 with k = %lld, %d rounds: checksum %lld\n", count, size, k, rounds, check);
    free(cases);
    free(ways);
    return 0;
}

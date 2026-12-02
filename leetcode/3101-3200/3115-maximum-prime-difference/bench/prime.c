// LeetCode #3115 bench -- the ★ arm: a sieve up to 100, then the first
// prime from the left and the first from the right.
#include <stdio.h>
#include <stdlib.h>

static long long maximum_prime_difference(const long long *nums, long n) {
    int prime[101];
    for (int i = 0; i <= 100; i++) prime[i] = 1;
    prime[0] = prime[1] = 0;
    for (int p = 2; p <= 10; p++)
        if (prime[p])
            for (int m = p * p; m <= 100; m += p) prime[m] = 0;
    long first = 0;
    while (!prime[nums[first]]) first++;
    long last = n - 1;
    while (!prime[nums[last]]) last--;
    return last - first;
}

static long long seed = 3115;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 30;
    const long n = 500000;
    static const long long composite[6] = {1, 4, 6, 8, 9, 10};
    // the first and last two fifths hold no prime, so each scan walks
    // two fifths of the array; the middle fifth is any value from 1 to 100
    long long *cases = malloc(sizeof(long long) * count * n);
    for (int c = 0; c < count; c++)
        for (long i = 0; i < n; i++)
            cases[(long)c * n + i] = (i < 2 * n / 5 || i >= 3 * n / 5) ? composite[next_random() % 6] : 1 + next_random() % 100;
    long long check = 0;
    for (int c = 0; c < count; c++) check = (check * 31 + maximum_prime_difference(cases + (long)c * n, n)) % 1000000007;
    printf("%d arrays of %ld values: checksum %lld\n", count, n, check);
    free(cases);
    return 0;
}

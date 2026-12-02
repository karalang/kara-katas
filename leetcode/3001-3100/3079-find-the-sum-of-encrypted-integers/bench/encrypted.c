// LeetCode #3079 bench -- the ★ arm: each value's digits peeled off,
// the largest times the repunit of as many ones as digits.
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long sum_of_encrypted_int(const long long *nums, int n) {
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        long long rest = nums[i], largest = 0, ones = 0;
        while (rest > 0) {
            if (rest % 10 > largest) largest = rest % 10;
            ones = ones * 10 + 1;
            rest /= 10;
        }
        sum += largest * ones;
    }
    return sum;
}

int main(void) {
    int count = 200, size = 1000, rounds = 25;
    long long seed = 3079;
    long long *cases = malloc(sizeof(long long) * count * size);
    for (int c = 0; c < count; c++)
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            cases[(long long)c * size + i] = 1 + (hi * 32768 + lo) % 1000000000;
        }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + sum_of_encrypted_int(cases + (long long)c * size, size) % 1000000007 + round) % 1000000007;
    printf("%d arrays of %d values up to 10^9, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(cases);
    return 0;
}

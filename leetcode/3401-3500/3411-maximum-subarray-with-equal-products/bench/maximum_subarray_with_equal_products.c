// LeetCode #3411 bench -- C: the star arm (sliding
// window over pairwise-coprime subarrays, prime-factor
// counts for 2, 3, 5, 7, answer floored at min(n, 2))
// on 400 queries from the LCG, each of length 10000
// with values in 1..10. The checksum folds in each
// answer.
#include <stdio.h>
#include <stdlib.h>

static long long max_length(const long long *nums, long long n) {
    long long counts[8] = {0};
    long long bad = 0;
    long long left = 0;
    long long ans = 0;
    static const long long primes[4] = {2, 3, 5, 7};
    for (long long right = 0; right < n; right++) {
        for (int i = 0; i < 4; i++) {
            long long p = primes[i];
            if (nums[right] % p == 0) {
                counts[p] += 1;
                if (counts[p] == 2) {
                    bad += 1;
                }
            }
        }
        while (bad > 0) {
            for (int i = 0; i < 4; i++) {
                long long p = primes[i];
                if (nums[left] % p == 0) {
                    if (counts[p] == 2) {
                        bad -= 1;
                    }
                    counts[p] -= 1;
                }
            }
            left += 1;
        }
        if (right - left + 1 > ans) {
            ans = right - left + 1;
        }
    }
    long long floor = n < 2 ? n : 2;
    return ans > floor ? ans : floor;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3411;
    long long check = 0;
    long long *nums = malloc(10000 * sizeof(long long));
    for (int q = 0; q < 400; q++) {
        for (int i = 0; i < 10000; i++) {
            nums[i] = 1 + next_random(&seed) % 10;
        }
        check = (check * 131 + max_length(nums, 10000)) % 1000000007;
    }
    free(nums);
    printf("400 queries: checksum %lld\n", check);
    return 0;
}

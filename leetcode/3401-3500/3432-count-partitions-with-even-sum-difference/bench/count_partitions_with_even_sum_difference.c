// LeetCode #3432 bench -- C: the star arm (total
// parity; the sum is an index loop) on 200 arrays
// from the LCG, each 25000 values in 1..100. The
// checksum folds in each answer. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long count_partitions(const long long *nums, long long n) {
    if (n < 2) {
        return 0;
    }
    long long total = 0;
    for (long long i = 0; i < n; i++) {
        total += nums[i];
    }
    return total % 2 == 0 ? n - 1 : 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3432;
    long long check = 0;
    long long *nums = malloc(25000 * sizeof(long long));
    for (int q = 0; q < 200; q++) {
        for (int i = 0; i < 25000; i++) {
            nums[i] = 1 + next_random(&seed) % 100;
        }
        long long got = count_partitions(nums, 25000);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

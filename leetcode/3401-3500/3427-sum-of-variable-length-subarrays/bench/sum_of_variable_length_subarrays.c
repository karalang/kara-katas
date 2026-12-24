// LeetCode #3427 bench -- C: the star arm (prefix
// sums, each subarray a prefix difference; C has no
// scan, so the prefix array is an index loop) on 200
// arrays from the LCG, each 50000 values in 1..1000,
// far beyond the constraint box (n <= 100) so the
// scan is measurable. The checksum folds in each
// answer. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long subarray_sum(const long long *nums, long long n,
                              long long *prefix) {
    prefix[0] = 0;
    for (long long i = 0; i < n; i++) {
        prefix[i + 1] = prefix[i] + nums[i];
    }
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] < 0) {
            continue;
        }
        long long start = i - nums[i];
        if (start < 0) {
            start = 0;
        }
        ans += prefix[i + 1] - prefix[start];
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3427;
    long long check = 0;
    long long *nums = malloc(50000 * sizeof(long long));
    long long *prefix = malloc(50001 * sizeof(long long));
    for (int q = 0; q < 200; q++) {
        for (int i = 0; i < 50000; i++) {
            nums[i] = 1 + next_random(&seed) % 1000;
        }
        long long got = subarray_sum(nums, 50000, prefix);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    free(prefix);
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

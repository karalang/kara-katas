// LeetCode #3423 bench -- C: the star arm (adjacent
// pairs plus the wrap pair; C has no windows
// iterator, so the pairs are an index loop) on 100
// arrays from the LCG, each 100000 values in
// -1000..1000, far beyond the constraint box
// (n <= 100, values +-100) so the scan is measurable.
// The checksum folds in each answer. Generation is
// inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long max_adjacent_distance(const long long *nums,
                                       long long n) {
    if (n < 2) {
        return 0;
    }
    long long best = 0;
    for (long long i = 0; i + 1 < n; i++) {
        long long d = nums[i + 1] - nums[i];
        if (d < 0) {
            d = -d;
        }
        if (d > best) {
            best = d;
        }
    }
    long long wrap = nums[0] - nums[n - 1];
    if (wrap < 0) {
        wrap = -wrap;
    }
    if (wrap > best) {
        best = wrap;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3423;
    long long check = 0;
    long long *nums = malloc(100000 * sizeof(long long));
    for (int q = 0; q < 100; q++) {
        for (int i = 0; i < 100000; i++) {
            nums[i] = next_random(&seed) % 2001 - 1000;
        }
        long long got = max_adjacent_distance(nums, 100000);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    printf("100 queries: checksum %lld\n", check);
    return 0;
}

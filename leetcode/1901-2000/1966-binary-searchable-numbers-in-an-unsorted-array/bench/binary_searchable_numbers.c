// LeetCode #1966 bench -- C: the star arm (prefix-max and
// suffix-min arrays) on 100 rounds of 50000-element block-shuffled
// permutations from the LCG: blocks of 16 consecutive values, each
// block Fisher-Yates shuffled within itself, so the value ranges
// increase block by block. A purely shuffled permutation of this
// size almost always has no searchable number at all (the expected
// count is about 2 / n), so the block structure is what keeps the
// per-round count substantial and varying.
#include <stdio.h>
#include <stdlib.h>

static long long binary_searchable_numbers(const long long *nums, long long n) {
    if (n == 0) return 0;
    long long *prefix_max = malloc((size_t)n * sizeof(long long));
    long long *suffix_min = malloc((size_t)n * sizeof(long long));
    if (!prefix_max || !suffix_min) exit(1);
    for (long long i = 0; i < n; i++) {
        if (i == 0 || nums[i] > prefix_max[i - 1]) {
            prefix_max[i] = nums[i];
        } else {
            prefix_max[i] = prefix_max[i - 1];
        }
    }
    for (long long i = n - 1; i >= 0; i--) {
        if (i == n - 1 || nums[i] < suffix_min[i + 1]) {
            suffix_min[i] = nums[i];
        } else {
            suffix_min[i] = suffix_min[i + 1];
        }
    }
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        if (prefix_max[i] == nums[i] && suffix_min[i] == nums[i]) count++;
    }
    free(prefix_max);
    free(suffix_min);
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long n = 50000;
    long long *a = malloc((size_t)n * sizeof(long long));
    if (!a) return 1;
    long long seed = 1966;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (long long i = 0; i < n; i++) a[i] = i - n / 2;
        for (long long start = 0; start < n; start += 16) {
            long long end = start + 16 < n ? start + 16 : n;
            for (long long i = end - 1; i > start; i--) {
                long long j = start + next_random(&seed) % (i - start + 1);
                long long tmp = a[i];
                a[i] = a[j];
                a[j] = tmp;
            }
        }
        long long got = binary_searchable_numbers(a, n);
        check = (check * 131 + got) % 1000000007;
    }
    free(a);
    printf("100 rounds of 50000 block-shuffled: checksum %lld\n", check);
    return 0;
}

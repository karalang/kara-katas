// LeetCode #3397 bench -- C: the star arm (sort, then assign each
// element the smallest free value in [v - k, v + k]) on
// 200 random arrays from the LCG: 20000 values in
// 0..32767 with k in 0..20 drawn per case. The checksum
// folds in each answer.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_ll(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

static long long max_distinct_elements(const long long *nums, long long n,
                                       long long k, long long *scratch) {
    memcpy(scratch, nums, (size_t)n * sizeof(long long));
    qsort(scratch, (size_t)n, sizeof(long long), cmp_ll);
    long long prev = 0;
    int have_prev = 0;
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        long long v = scratch[i];
        long long lo = v - k;
        if (have_prev && prev + 1 > lo) {
            lo = prev + 1;
        }
        if (lo <= v + k) {
            count++;
            prev = lo;
            have_prev = 1;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3397;
    long long check = 0;
    long long *nums = malloc(20000 * sizeof(long long));
    long long *scratch = malloc(20000 * sizeof(long long));
    for (int c = 0; c < 200; c++) {
        long long k = next_random(&seed) % 21;
        for (long long i = 0; i < 20000; i++) {
            nums[i] = next_random(&seed) % 32768;
        }
        check = (check * 131 +
                 max_distinct_elements(nums, 20000, k, scratch)) %
                1000000007;
    }
    free(nums);
    free(scratch);
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}

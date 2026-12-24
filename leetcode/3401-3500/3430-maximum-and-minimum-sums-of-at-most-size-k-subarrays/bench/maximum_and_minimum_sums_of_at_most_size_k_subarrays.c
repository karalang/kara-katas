// LeetCode #3430 bench -- C: the star arm
// (monotonic-stack contribution counting with the
// length cap counted by inclusion-exclusion; C has
// no vec, so the boundary and stack arrays are
// caller-owned buffers reused across queries) on 12
// arrays from the LCG, each 50000 values in
// -1000..1000 with k = 1000. The checksum folds in
// each answer (Euclidean remainder, since answers
// can be negative). Generation is inside the timed
// region.
#include <stdio.h>
#include <stdlib.h>

static long long tri(long long t) {
    return t < 0 ? 0 : (t + 1) * (t + 2) / 2;
}

static long long count_pairs(long long left, long long right, long long k) {
    long long cap = k - 1;
    return tri(cap) - tri(cap - left) - tri(cap - right) +
           tri(cap - left - right);
}

static long long contribution(const long long *nums, long long n, long long k,
                              int is_min, long long *prev_bound,
                              long long *next_bound, long long *stack) {
    long long sp = 0;
    for (long long i = 0; i < n; i++) {
        while (sp > 0 &&
               (is_min ? nums[stack[sp - 1]] >= nums[i]
                       : nums[stack[sp - 1]] <= nums[i])) {
            sp--;
        }
        prev_bound[i] = sp > 0 ? stack[sp - 1] : -1;
        stack[sp++] = i;
    }
    sp = 0;
    for (long long i = n - 1; i >= 0; i--) {
        while (sp > 0 &&
               (is_min ? nums[stack[sp - 1]] > nums[i]
                       : nums[stack[sp - 1]] < nums[i])) {
            sp--;
        }
        next_bound[i] = sp > 0 ? stack[sp - 1] : n;
        stack[sp++] = i;
    }
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        ans += nums[i] * count_pairs(i - prev_bound[i], next_bound[i] - i, k);
    }
    return ans;
}

static long long min_max_subarray_sum(const long long *nums, long long n,
                                      long long k, long long *prev_bound,
                                      long long *next_bound,
                                      long long *stack) {
    if (k <= 0 || n == 0) {
        return 0;
    }
    long long kk = k < n ? k : n;
    return contribution(nums, n, kk, 1, prev_bound, next_bound, stack) +
           contribution(nums, n, kk, 0, prev_bound, next_bound, stack);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3430;
    long long check = 0;
    long long *nums = malloc(50000 * sizeof(long long));
    long long *prev_bound = malloc(50000 * sizeof(long long));
    long long *next_bound = malloc(50000 * sizeof(long long));
    long long *stack = malloc(50000 * sizeof(long long));
    for (int q = 0; q < 12; q++) {
        for (int i = 0; i < 50000; i++) {
            nums[i] = next_random(&seed) % 2001 - 1000;
        }
        long long got =
            min_max_subarray_sum(nums, 50000, 1000, prev_bound, next_bound, stack);
        check = (check * 131 + got) % 1000000007;
        if (check < 0) {
            check += 1000000007;
        }
    }
    free(nums);
    free(prev_bound);
    free(next_bound);
    free(stack);
    printf("12 queries: checksum %lld\n", check);
    return 0;
}

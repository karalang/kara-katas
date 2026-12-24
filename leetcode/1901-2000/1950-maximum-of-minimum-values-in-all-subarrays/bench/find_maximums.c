// LeetCode #1950 bench -- C: the star arm (monotonic-stack spans
// plus suffix maximum) on 100 rounds of 50000-number arrays from the
// LCG, values below 1000000, each round's answer folded element by
// element into the checksum.
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

static void find_maximums(const long long *nums, long long n,
                          long long *prev, long long *stack,
                          long long *ans) {
    long long top = 0;
    for (long long i = 0; i < n; i++) {
        while (top > 0 && nums[stack[top - 1]] >= nums[i]) top--;
        prev[i] = top > 0 ? stack[top - 1] : -1;
        stack[top++] = i;
    }
    for (long long i = 0; i < n; i++) ans[i] = LLONG_MIN;
    top = 0;
    for (long long i = n - 1; i >= 0; i--) {
        while (top > 0 && nums[stack[top - 1]] > nums[i]) top--;
        long long next = top > 0 ? stack[top - 1] : n;
        long long span = next - prev[i] - 1;
        if (nums[i] > ans[span - 1]) ans[span - 1] = nums[i];
        stack[top++] = i;
    }
    for (long long i = n - 2; i >= 0; i--) {
        if (ans[i + 1] > ans[i]) ans[i] = ans[i + 1];
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long *nums = malloc(50000 * sizeof(long long));
    long long *prev = malloc(50000 * sizeof(long long));
    long long *stack = malloc(50000 * sizeof(long long));
    long long *ans = malloc(50000 * sizeof(long long));
    if (!nums || !prev || !stack || !ans) return 1;
    long long seed = 1950;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (long long i = 0; i < 50000; i++) {
            nums[i] = next_random(&seed) % 1000000;
        }
        find_maximums(nums, 50000, prev, stack, ans);
        for (long long i = 0; i < 50000; i++) {
            check = (check * 131 + ans[i] + 1) % 1000000007;
        }
    }
    free(nums);
    free(prev);
    free(stack);
    free(ans);
    printf("100 rounds of 50000-number arrays: checksum %lld\n", check);
    return 0;
}

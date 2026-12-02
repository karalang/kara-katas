// LeetCode #1856: Maximum Subarray Min-Product -- the bench in C: the ★ arm
// over 100 calls on 20 lists of 10^5 numbers up to 10^7, built once, each
// call's list drawn from the checksum so far. Each call is handed a pointer
// to the list, not a copy.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_sum_min_product(const int64_t *nums, int64_t n) {
    int64_t *prefix = malloc(sizeof(int64_t) * (size_t)(n + 1));
    int64_t *left = malloc(sizeof(int64_t) * (size_t)n);
    int64_t *right = malloc(sizeof(int64_t) * (size_t)n);
    int64_t *stack = malloc(sizeof(int64_t) * (size_t)n);
    prefix[0] = 0;
    for (int64_t i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++) {
        while (top > 0 && nums[stack[top - 1]] >= nums[i]) top--;
        left[i] = top > 0 ? stack[top - 1] : -1;
        stack[top++] = i;
    }
    top = 0;
    for (int64_t i = n - 1; i >= 0; i--) {
        while (top > 0 && nums[stack[top - 1]] >= nums[i]) top--;
        right[i] = top > 0 ? stack[top - 1] : n;
        stack[top++] = i;
    }
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t v = nums[i] * (prefix[right[i]] - prefix[left[i] + 1]);
        if (v > best) best = v;
    }
    free(prefix);
    free(left);
    free(right);
    free(stack);
    return best % 1000000007;
}

static int64_t seed = 1856;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t high = next_random();
    return high * 32768 + next_random();
}

static int64_t lists[20][100000];

int main(void) {
    for (int l = 0; l < 20; l++)
        for (int i = 0; i < 100000; i++) lists[l][i] = 1 + wide_random() % 10000000;
    int64_t check = 0;
    for (int64_t call = 0; call < 100; call++) {
        check = (check * 31 + max_sum_min_product(lists[(check * 7 + call) % 20], 100000)) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}

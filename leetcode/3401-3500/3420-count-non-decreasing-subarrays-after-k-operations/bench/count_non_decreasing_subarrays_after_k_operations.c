// LeetCode #3420 bench -- C: the star arm
// (right-to-left sliding window over monotonic
// blocks) on 20 arrays from the LCG, each 100000
// long (the constraint maximum) with values in
// 0..999 and k = 5000. The checksum folds in each
// answer. Generation is inside the timed region.
// The block deque is a pair of arrays with head
// and tail cursors: prepending consumes a slot
// below head, merging and shrinking move the
// cursors inward, so n slots always suffice.
#include <stdio.h>
#include <stdlib.h>

static long long count_non_decreasing_subarrays_after_k_operations(const long long *nums, long long n,
                        long long k) {
    if (n == 0) {
        return 0;
    }
    long long *values = malloc(n * sizeof(long long));
    long long *counts = malloc(n * sizeof(long long));
    long long head = n;
    long long tail = n;
    long long cost = 0;
    long long r = n - 1;
    long long ans = 0;
    for (long long l = n - 1; l >= 0; l--) {
        long long x = nums[l];
        long long merged = 1;
        while (head < tail && values[head] <= x) {
            cost += (x - values[head]) * counts[head];
            merged += counts[head];
            head++;
        }
        head--;
        values[head] = x;
        counts[head] = merged;
        while (cost > k && r >= l) {
            cost -= values[tail - 1] - nums[r];
            counts[tail - 1]--;
            if (counts[tail - 1] == 0) {
                tail--;
            }
            r--;
        }
        if (r >= l) {
            ans += r - l + 1;
        }
    }
    free(values);
    free(counts);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3420;
    long long check = 0;
    long long *nums = malloc(100000 * sizeof(long long));
    for (int q = 0; q < 20; q++) {
        for (int i = 0; i < 100000; i++) {
            nums[i] = next_random(&seed) % 1000;
        }
        long long got = count_non_decreasing_subarrays_after_k_operations(nums, 100000, 5000);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    printf("20 queries: checksum %lld\n", check);
    return 0;
}

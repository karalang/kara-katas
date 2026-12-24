// LeetCode #1918 bench -- C: the star arm (binary search on the
// answer, sliding-window count) on 50 rounds of 20000 numbers of 1
// to 100 from the LCG, k = 200000.
#include <stdio.h>

#define N 20000

static long long count_leq(const long long *nums, long long limit) {
    long long left = 0;
    long long sum = 0;
    long long count = 0;
    for (long long right = 0; right < N; right++) {
        sum += nums[right];
        while (sum > limit) {
            sum -= nums[left];
            left++;
        }
        count += right - left + 1;
    }
    return count;
}

static long long kth_smallest_subarray_sum(const long long *nums, long long k) {
    long long lo = 1;
    long long hi = 0;
    for (int i = 0; i < N; i++) hi += nums[i];
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (count_leq(nums, mid) >= k) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    return lo;
}

int main(void) {
    static long long nums[N];
    long long seed = 1918;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums[i] = 1 + (seed / 65536) % 100;
        }
        long long got = kth_smallest_subarray_sum(nums, 200000);
        check = (check * 131 + got) % 1000000007;
    }
    printf("50 rounds of 20000 numbers, k=200000: checksum %lld\n", check);
    return 0;
}

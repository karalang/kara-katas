// LeetCode #3471 bench -- C: the star arm (k = 1
// largest occurring once, counted in a 51-entry
// frequency table over the value range, k = n the
// maximum, otherwise the larger unique endpoint) on
// 100 random arrays of n = 100000 from the LCG, values
// in 0..50, scaled far beyond the n <= 50 constraint
// so the work is measurable. k cycles 1, n, n / 2 by
// case index so all three branches run; at this n and
// value range every value repeats, so the k = 1 and
// middle answers saturate at -1 and k = n at 50, but
// each branch still scans the whole array. The
// checksum folds in each answer + 1.
#include <stdio.h>

#define N 100000

static long long endpoint(const long long *nums, int i) {
    long long count = 0;
    for (int j = 0; j < N; j++)
        if (nums[j] == nums[i]) count++;
    return count == 1 ? nums[i] : -1;
}

static long long largest_integer(const long long *nums, long long k) {
    if (k == 1) {
        long long counts[51] = {0};
        for (int i = 0; i < N; i++) counts[nums[i]]++;
        long long ans = -1;
        for (int x = 0; x < 51; x++)
            if (counts[x] == 1 && x > ans) ans = x;
        return ans;
    }
    if (k == N) {
        long long ans = -1;
        for (int i = 0; i < N; i++)
            if (nums[i] > ans) ans = nums[i];
        return ans;
    }
    long long first = endpoint(nums, 0);
    long long last = endpoint(nums, N - 1);
    return first > last ? first : last;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums[N];
    long long seed = 3471;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = next_random(&seed) % 51;
        long long k = c % 3 == 0 ? 1 : c % 3 == 1 ? N : N / 2;
        check = (check * 131 + largest_integer(nums, k) + 1) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}

// LeetCode #3555 bench -- C: the
// star arm (prefix-max and
// suffix-min boundary scans per
// window, answer the first-to-last
// unsettled span or 0) on 30 arrays
// of n = 1000 with k = 500, generated
// in the loop from the LCG (seed
// 3555), values in 1..1000000.
// Generation is inside the timed
// region. The checksum folds in
// every window answer as check =
// (check * 131 + got + 1) %
// 1000000007.

#include <stdio.h>

#define N 1000
#define K 500

static long long min_subarray_sort(
        const long long *nums, long long n,
        long long k, long long *answer) {
    static long long prefix_max[K];
    static long long suffix_min[K];
    long long count = 0;
    if (k < 1 || k > n)
        return 0;
    for (long long s = 0; s < n - k + 1;
         s++) {
        const long long *window = nums + s;
        for (long long i = 0; i < k; i++) {
            if (i == 0) {
                prefix_max[i] = window[i];
            } else {
                prefix_max[i] =
                    prefix_max[i - 1]
                        > window[i]
                    ? prefix_max[i - 1]
                    : window[i];
            }
        }
        for (long long i = k - 1; i >= 0;
             i--) {
            if (i == k - 1) {
                suffix_min[i] = window[i];
            } else {
                suffix_min[i] =
                    suffix_min[i + 1]
                        < window[i]
                    ? suffix_min[i + 1]
                    : window[i];
            }
        }
        long long first = -1;
        long long last = -1;
        for (long long i = 0; i < k; i++) {
            int unsettled =
                (i > 0
                    && prefix_max[i - 1]
                        > window[i])
                || (i + 1 < k
                    && suffix_min[i + 1]
                        < window[i]);
            if (unsettled) {
                if (first < 0)
                    first = i;
                last = i;
            }
        }
        answer[count++] =
            first < 0 ? 0 : last - first + 1;
    }
    return count;
}

static long long next_random(
        long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long n = N;
    long long k = K;
    long long seed = 3555;
    long long check = 0;
    static long long nums[N];
    static long long answer[N];
    for (long long c = 0; c < 30; c++) {
        for (long long i = 0; i < n; i++)
            nums[i] = 1
                + next_random(&seed)
                    % 1000000;
        long long count =
            min_subarray_sort(nums, n, k,
                              answer);
        for (long long i = 0; i < count;
             i++)
            check = (check * 131
                + answer[i] + 1)
                % 1000000007LL;
    }
    printf("30 cases: checksum %lld\n",
           check);
    return 0;
}

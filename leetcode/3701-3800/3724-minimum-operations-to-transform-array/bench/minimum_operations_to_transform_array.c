/* Bench for LeetCode #3724: the star
 * arm on 300 cases generated in the
 * loop, each nums1 of 1000 values in
 * 1..100000 then nums2 of 1001 values
 * in 1..100000, from the LCG seeded
 * 3724 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Each case runs the one-pass interval
 * scan; generation is inside the
 * timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * ((check * 131 + ans) % 1000000007 +
 * 1000000007) % 1000000007 and prints
 * "300 cases: checksum N". */

#include <stdio.h>

#define N 1000

static long long min_operations(
        long long *nums1, long long *nums2) {
    long long target = nums2[N];
    long long total = 1;
    int covered = 0;
    long long extra = 1000000000LL;
    for (int i = 0; i < N; i++) {
        long long lo = nums1[i] < nums2[i]
            ? nums1[i] : nums2[i];
        long long hi = nums1[i] > nums2[i]
            ? nums1[i] : nums2[i];
        long long d1 = nums1[i] - target;
        long long d2 = nums2[i] - target;
        total += hi - lo;
        if (lo <= target && target <= hi)
            covered = 1;
        if (d1 < 0) d1 = -d1;
        if (d2 < 0) d2 = -d2;
        if (d1 < extra) extra = d1;
        if (d2 < extra) extra = d2;
    }
    if (!covered)
        total += extra;
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3724;
    long long check = 0;
    long long nums1[N];
    long long nums2[N + 1];
    for (int c = 0; c < 300; c++) {
        for (int t = 0; t < N; t++)
            nums1[t] = 1
                + next_random(&seed) % 100000;
        for (int t = 0; t < N + 1; t++)
            nums2[t] = 1
                + next_random(&seed) % 100000;
        check = ((check * 131
            + min_operations(nums1, nums2))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("300 cases: checksum %lld\n", check);
    return 0;
}

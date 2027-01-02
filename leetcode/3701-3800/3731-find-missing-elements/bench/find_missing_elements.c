/* Bench for LeetCode #3731: the star arm
 * on 5000 cases generated in the
 * loop, each 128 unique values (first
 * value 1..5, each later value up by
 * 1..3, so 0..2 integers are missing
 * between neighbours) shuffled by
 * Fisher-Yates, from the LCG seeded
 * 3731 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Each case sorts a copy and
 * enumerates the gaps between
 * adjacent values; generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer's length and then its values
 * with fold(check, v) = ((check * 131
 * + v) % 1000000007 + 1000000007) %
 * 1000000007 and prints "5000 cases:
 * checksum N". */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_ll(const void *x,
        const void *y) {
    long long a = *(const long long *)x;
    long long b = *(const long long *)y;
    if (a < b) return -1;
    if (a > b) return 1;
    return 0;
}

static long long find_missing_elements(
        long long *nums, long long n,
        long long *ans) {
    long long a[128];
    memcpy(a, nums, sizeof(long long)
        * (size_t)n);
    qsort(a, (size_t)n, sizeof(long long),
        cmp_ll);
    long long count = 0;
    for (long long i = 0; i + 1 < n; i++) {
        for (long long x = a[i] + 1;
                x < a[i + 1]; x++) {
            ans[count++] = x;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3731;
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        long long nums[128];
        long long v = 1
            + next_random(&seed) % 5;
        for (int i = 0; i < 128; i++) {
            if (i > 0) {
                v += 1
                    + next_random(&seed) % 3;
            }
            nums[i] = v;
        }
        for (long long i = 127; i > 0; i--) {
            long long j = next_random(&seed)
                % (i + 1);
            long long tmp = nums[i];
            nums[i] = nums[j];
            nums[j] = tmp;
        }
        long long ans[512];
        long long count =
            find_missing_elements(nums, 128,
                ans);
        check = ((check * 131 + count)
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
        for (long long i = 0; i < count; i++) {
            check = ((check * 131 + ans[i])
                % 1000000007LL + 1000000007LL)
                % 1000000007LL;
        }
    }
    printf("5000 cases: checksum %lld\n",
        check);
    return 0;
}

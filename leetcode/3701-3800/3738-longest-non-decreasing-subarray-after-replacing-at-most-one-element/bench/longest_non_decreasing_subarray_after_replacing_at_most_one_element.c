/* Bench for LeetCode #3738: the star arm
 * on 3000 cases generated in the
 * loop, each 1024 values in 0..7 from the
 * LCG seeded 3738 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw
 * = state / 65536; one draw per value,
 * value = draw % 8), continuing across
 * cases. Each case builds prefix and
 * suffix non-decreasing runs and tries
 * every index as the replaced element;
 * generation is inside the timed region
 * for every implementation. The sink
 * folds each answer with fold(check,
 * ans) = ((check * 131 + ans) %
 * 1000000007 + 1000000007) % 1000000007
 * and prints "3000 cases: checksum
 * N". */

#include <stdio.h>
#include <stdlib.h>

static long long longest_non_decreasing_after_replacement(
        long long *nums, long long n) {
    if (n == 0) return 0;
    long long *left =
        malloc(sizeof(long long) * n);
    long long *right =
        malloc(sizeof(long long) * n);
    for (long long i = 0; i < n; i++) {
        if (i > 0 && nums[i - 1] <= nums[i]) {
            left[i] = left[i - 1] + 1;
        } else {
            left[i] = 1;
        }
        right[i] = 1;
    }
    for (long long i = n - 2; i >= 0; i--) {
        if (nums[i] <= nums[i + 1]) {
            right[i] = right[i + 1] + 1;
        }
    }
    long long best = 1;
    for (long long i = 0; i < n; i++) {
        long long l = i > 0 ? left[i - 1] : 0;
        long long r =
            i + 1 < n ? right[i + 1] : 0;
        long long cand;
        if (i == 0 || i == n - 1
                || nums[i - 1] <= nums[i + 1]) {
            cand = l + 1 + r;
        } else if (l > r) {
            cand = l + 1;
        } else {
            cand = r + 1;
        }
        if (cand > best) best = cand;
    }
    free(left);
    free(right);
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3738;
    long long check = 0;
    for (int c = 0; c < 3000; c++) {
        long long nums[1024];
        for (int t = 0; t < 1024; t++) {
            nums[t] = next_random(&seed) % 8;
        }
        check = ((check * 131
            + longest_non_decreasing_after_replacement(nums, 1024))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("3000 cases: checksum %lld\n",
        check);
    return 0;
}

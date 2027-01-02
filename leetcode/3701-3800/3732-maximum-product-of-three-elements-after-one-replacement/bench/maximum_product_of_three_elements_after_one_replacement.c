/* Bench for LeetCode #3732: the star arm on
 * 5000 cases generated in the loop, each 512
 * values in -100000..100000 from the LCG seeded
 * 3732 (state = (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536; two draws
 * a, b per value, value = (a * 32768 + b) %
 * 200001 - 100000), continuing across cases.
 * Each case keeps the two largest absolute
 * values in one pass and multiplies them by
 * 100000; generation is inside the timed region
 * for every implementation. The sink folds each
 * answer with fold(check, ans) = ((check * 131
 * + ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "5000 cases: checksum
 * N". */

#include <stdio.h>
#include <stdlib.h>

static long long max_product(
        long long *nums, long long n) {
    if (n < 3) return 0;
    long long top = 0, second = 0;
    for (long long i = 0; i < n; i++) {
        long long x = llabs(nums[i]);
        if (x > top) {
            second = top;
            top = x;
        } else if (x > second) {
            second = x;
        }
    }
    return top * second * 100000LL;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3732;
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        long long nums[512];
        for (int t = 0; t < 512; t++) {
            long long a = next_random(&seed);
            long long b = next_random(&seed);
            nums[t] = (a * 32768 + b) % 200001
                - 100000;
        }
        check = ((check * 131
            + max_product(nums, 512))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("5000 cases: checksum %lld\n",
        check);
    return 0;
}

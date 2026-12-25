/* Bench for LeetCode #3576: the star arm on
 * 30 cases of n = 100000 with k = 50000,
 * generated in the loop from the LCG (seed
 * 3576, continuing across cases): each
 * value is 1 - 2 * (draw % 2), so 1 or -1
 * with equal chance, and the budget sits at
 * the mean forced-flip count, so about half
 * the cases answer true. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer as a bit, got = 1 for true and 0
 * for false, as check = (check * 131 + got
 * % 1000000007) % 1000000007 and prints "30
 * cases: checksum N". */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static int can_make_equal(const i64 *nums, i64 n, i64 k) {
    if (n <= 1) {
        return 1;
    }
    const i64 targets[2] = {1, -1};
    for (int ti = 0; ti < 2; ti++) {
        i64 target = targets[ti];
        int carry = 0;
        i64 ops = 0;
        for (i64 i = 0; i < n - 1; i++) {
            i64 eff = carry ? -nums[i] : nums[i];
            if (eff != target) {
                ops += 1;
                carry = 1;
            } else {
                carry = 0;
            }
        }
        i64 last = carry ? -nums[n - 1] : nums[n - 1];
        if (last == target && ops <= k) {
            return 1;
        }
    }
    return 0;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3576;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 100000);
    for (int c = 0; c < 30; c++) {
        for (int i = 0; i < 100000; i++) {
            nums[i] = 1 - 2 * (next_random(&seed) % 2);
        }
        i64 got = can_make_equal(nums, 100000, 50000);
        check = (check * 131 + got % 1000000007LL) % 1000000007LL;
    }
    free(nums);
    printf("30 cases: checksum %lld\n", check);
    return 0;
}

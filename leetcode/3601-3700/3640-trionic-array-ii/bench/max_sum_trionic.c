/*
 * Bench for LeetCode #3640: the star
 * arm on 20 queries, each at the
 * constraint ceiling of n = 100000,
 * generated in the loop from the LCG
 * seeded 3640 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each query draws a
 * kind, then the first and middle
 * segment lengths a and b, each uniform
 * in 20000..39999 steps (the last
 * segment takes the remaining 99999 - a
 * - b steps), then one step size
 * uniform in 1..3 per step, walking up
 * from -30000, then down, then up. Kind
 * 0 is trionic as built; kind 1 flips
 * the very last step down, trimming the
 * best final segment by one step while
 * the scan still walks the whole array
 * either way. Values stay within about
 * -90000..90000, inside the constraint
 * range, and every query has a trionic
 * subarray. Generation is inside the
 * timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 +
 * answer + 400000000000000) %
 * 1000000007 and prints "20 cases:
 * checksum N".
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 max_sum_trionic(const i64 *nums,
                           i64 n) {
    const i64 neg = -400000000000000LL;
    if (n < 4) {
        return neg;
    }
    i64 ans = neg;
    i64 up1 = 0;
    i64 down = 0;
    i64 up2 = 0;
    int has_up1 = 0;
    int has_down = 0;
    int has_up2 = 0;
    for (i64 i = 1; i < n; i++) {
        if (nums[i] > nums[i - 1]) {
            i64 new_up2 = neg;
            int new_has_up2 = 0;
            if (has_down) {
                if (down + nums[i] > new_up2) {
                    new_up2 = down + nums[i];
                }
                new_has_up2 = 1;
            }
            if (has_up2) {
                if (up2 + nums[i] > new_up2) {
                    new_up2 = up2 + nums[i];
                }
                new_has_up2 = 1;
            }
            i64 cand = nums[i - 1] + nums[i];
            if (has_up1 && up1 + nums[i] > cand) {
                cand = up1 + nums[i];
            }
            up1 = cand;
            has_up1 = 1;
            has_down = 0;
            up2 = new_up2;
            has_up2 = new_has_up2;
            if (has_up2 && up2 > ans) {
                ans = up2;
            }
        } else if (nums[i] < nums[i - 1]) {
            i64 new_down = neg;
            int new_has_down = 0;
            if (has_up1) {
                if (up1 + nums[i] > new_down) {
                    new_down = up1 + nums[i];
                }
                new_has_down = 1;
            }
            if (has_down) {
                if (down + nums[i] > new_down) {
                    new_down = down + nums[i];
                }
                new_has_down = 1;
            }
            down = new_down;
            has_down = new_has_down;
            has_up1 = 0;
            has_up2 = 0;
        } else {
            has_up1 = 0;
            has_down = 0;
            has_up2 = 0;
        }
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    static i64 nums[100000];
    i64 state = 3640;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        i64 kind = next_random(&state) % 2;
        i64 a = 20000 + next_random(&state) % 20000;
        i64 b = 20000 + next_random(&state) % 20000;
        i64 c = 99999 - a - b;
        i64 cur = -30000;
        i64 len = 0;
        nums[len++] = cur;
        for (i64 i = 0; i < a; i++) {
            cur += 1 + next_random(&state) % 3;
            nums[len++] = cur;
        }
        for (i64 i = 0; i < b; i++) {
            cur -= 1 + next_random(&state) % 3;
            nums[len++] = cur;
        }
        for (i64 i = 0; i < c; i++) {
            i64 step =
                1 + next_random(&state) % 3;
            if (kind == 1 && i == c - 1) {
                cur -= step;
            } else {
                cur += step;
            }
            nums[len++] = cur;
        }
        check = (check * 131
            + max_sum_trionic(nums, len)
            + 400000000000000LL) % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

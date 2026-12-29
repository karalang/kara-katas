/*
 * Bench for LeetCode #3637: the star
 * arm on 20000 queries, each at the
 * constraint ceiling of n = 100,
 * generated in the loop from the LCG
 * seeded 3637 -- state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536 -- continuing
 * across queries. Each query draws a
 * kind, then the first and middle
 * segment lengths a and b, each
 * uniform in 20..39 steps (the last
 * segment takes the remaining
 * 99 - a - b steps), then one step
 * size uniform in 1..3 per step,
 * walking up from -300, then down,
 * then up. Kind 0 is trionic as
 * built; kind 1 flips the very last
 * step down, so the array rises,
 * falls, rises and falls once at the
 * end and is not trionic, while the
 * scan still walks the whole array
 * either way. Values stay within
 * -400..0, inside the -1000..1000
 * constraint range. Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * every answer bit as check =
 * (check * 131 + bit) % 1000000007
 * and prints "20000 cases: checksum
 * N".
 *
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static int is_trionic(const i64 *nums, i64 n) {
    if (n < 4) {
        return 0;
    }
    i64 i = 0;
    while (i + 1 < n && nums[i] < nums[i + 1]) {
        i++;
    }
    if (i == 0) {
        return 0;
    }
    i64 p = i;
    while (i + 1 < n && nums[i] > nums[i + 1]) {
        i++;
    }
    if (i == p || i == n - 1) {
        return 0;
    }
    while (i + 1 < n && nums[i] < nums[i + 1]) {
        i++;
    }
    return i == n - 1;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    i64 nums[100];
    i64 state = 3637;
    i64 check = 0;
    for (int q = 0; q < 20000; q++) {
        i64 kind = next_random(&state) % 2;
        i64 a = 20 + next_random(&state) % 20;
        i64 b = 20 + next_random(&state) % 20;
        i64 c = 99 - a - b;
        i64 cur = -300;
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
        i64 got = is_trionic(nums, len) ? 1 : 0;
        check = (check * 131 + got)
            % 1000000007LL;
    }
    printf("20000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

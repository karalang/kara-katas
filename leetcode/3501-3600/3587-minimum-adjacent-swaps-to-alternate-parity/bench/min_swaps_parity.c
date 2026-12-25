/*
 * Bench for LeetCode #3587: the star arm on 20
 * cases of n = 100000 (the constraint
 * ceiling), generated in the loop from the LCG
 * (seed 3587, continuing across cases). Each
 * case is a uniformly shuffled balanced parity
 * sequence -- exactly 50000 evens and 50000
 * odds, so both alternating patterns are
 * feasible and the displacement sums are large
 * (answers around 10^7) -- built by drawing a
 * parity per position and forcing the other
 * parity once one side runs out. Values are
 * distinct: evens are 2, 4, 6, ... and odds
 * 1, 3, 5, ... in order of appearance.
 * Generation is inside the timed region for
 * every implementation. The sink folds every
 * answer as check = (check * 131 + (got + 1) %
 * 1000000007) % 1000000007 and prints "20
 * cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 llabs_(i64 x) { return x < 0 ? -x : x; }

static i64 min_swaps_parity(const i64 *nums, i64 n) {
    i64 k = 0;
    i64 sum_even_first = 0;
    i64 sum_odd_first = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] % 2 == 0) {
            sum_even_first += llabs_(i - 2 * k);
            sum_odd_first += llabs_(i - (2 * k + 1));
            k += 1;
        }
    }
    i64 ans = -1;
    if (k == (n + 1) / 2) {
        ans = sum_even_first;
    }
    if (k == n / 2) {
        if (ans == -1 || sum_odd_first < ans) {
            ans = sum_odd_first;
        }
    }
    return ans;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3587;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 100000);
    for (int c = 0; c < 20; c++) {
        i64 evens_left = 50000;
        i64 odds_left = 50000;
        i64 ev = 0;
        i64 od = 0;
        for (i64 i = 0; i < 100000; i++) {
            i64 r = next_random(&seed);
            int take_even = r % 2 == 0;
            if (evens_left == 0) {
                take_even = 0;
            }
            if (odds_left == 0) {
                take_even = 1;
            }
            if (take_even) {
                ev += 1;
                nums[i] = 2 * ev;
                evens_left -= 1;
            } else {
                od += 1;
                nums[i] = 2 * od - 1;
                odds_left -= 1;
            }
        }
        i64 got = min_swaps_parity(nums, 100000);
        check = (check * 131 + (got + 1) % 1000000007)
            % 1000000007;
    }
    free(nums);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}

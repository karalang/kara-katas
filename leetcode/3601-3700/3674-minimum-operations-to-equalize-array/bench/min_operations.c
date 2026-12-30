/*
 * Bench for LeetCode #3674: the star arm on
 * 20000 cases generated in the loop. Each case
 * is 100 elements -- the length ceiling. The LCG
 * seeded 3674 (state = (state * 1103515245 +
 * 12345) % 2147483648) steps once per case and
 * continues across cases. When (state / 65536)
 * % 4 == 0 every element is the base value
 * 1 + state % 100000, so the case already has
 * all elements equal; otherwise element i is
 * 1 + (state + 37 * i) % 100000, 100 distinct
 * values in 1..100000, so the case needs the one
 * operation -- 4915 of the 20000 cases are of the
 * all-equal kind. Each case runs the full star
 * arm: the smallest and largest elements are
 * scanned for and compared. Generation is inside
 * the timed region for every implementation. The
 * sink folds every answer as check = (check *
 * 131 + ans) % 1000000007 and prints "20000
 * cases: checksum N".
 *
 */

#include <stdio.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 100

static i64 nums[MAXN];

static i64 min_operations(i64 n) {
    if (n == 0) return 0;
    i64 lo = nums[0];
    for (i64 i = 1; i < n; i++) {
        if (nums[i] < lo) lo = nums[i];
    }
    i64 hi = nums[0];
    for (i64 i = 1; i < n; i++) {
        if (nums[i] > hi) hi = nums[i];
    }
    return lo == hi ? 0 : 1;
}

int main(void) {
    i64 state = 3674;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        state = (state * 1103515245
            + 12345) % 2147483648;
        i64 base = 1 + state % 100000;
        i64 equal = (state / 65536) % 4 == 0;
        for (i64 i = 0; i < MAXN; i++) {
            if (equal) {
                nums[i] = base;
            } else {
                nums[i] = 1 + (state + 37 * i)
                    % 100000;
            }
        }
        i64 ans = min_operations(MAXN);
        check = (check * 131 + ans) % MOD;
    }
    printf("20000 cases: checksum %lld\n", check);
    return 0;
}

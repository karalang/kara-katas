/*
 * Bench for LeetCode #3595: the star arm on
 * 200 cases of n = 30000, generated in the
 * loop: for case c the once value is
 * -1500000000 + c, the twice value is
 * 1500000000 - c, and 9999 thrice values
 * i * 100003 - 500000000 + 17 * c for i in
 * 0..9999 (a range disjoint from both
 * exceptional values) are interleaved by
 * thirds -- value(i), value(i + 3333 mod
 * 9999), value(i + 6666 mod 9999) -- so the
 * three copies of each thrice value sit a
 * third of the array apart. Generation is
 * inside the timed region for every
 * implementation. The sink folds every
 * answer pair as check = (check * 131 + 3)
 * % 1000000007 and then, per value, check =
 * (check * 131 + (value & 4294967295) %
 * 1000000007) % 1000000007, and prints
 * "200 cases: checksum N".
 *
 * The array is a fixed-size stack array
 * (n = 30000) reused across cases, where
 * the other mirrors allocate a fresh list
 * per case, so its time is not like-for-like
 * on allocation.
 */

#include <stdio.h>

typedef long long i64;

static i64 to_signed32(i64 pattern) {
    if (pattern >= 2147483648LL) {
        return pattern - 4294967296LL;
    }
    return pattern;
}

static void once_twice(const i64 *nums, i64 n,
                       i64 *out) {
    i64 ones = 0, twos = 0;
    for (i64 i = 0; i < n; i++) {
        i64 u = nums[i] & 4294967295LL;
        i64 new_ones = (ones ^ u) & ~twos;
        twos = (twos ^ u) & ~new_ones;
        ones = new_ones;
    }
    i64 diff = ones | twos;
    if (diff == 0) {
        out[0] = 0;
        out[1] = 0;
        return;
    }
    i64 bit = 1;
    while ((diff & bit) == 0) bit <<= 1;
    int a_in_one = (ones & bit) != 0;
    i64 ones0 = 0, twos0 = 0;
    i64 ones1 = 0, twos1 = 0;
    for (i64 i = 0; i < n; i++) {
        i64 u = nums[i] & 4294967295LL;
        if ((u & bit) != 0) {
            i64 new_ones = (ones1 ^ u) & ~twos1;
            twos1 = (twos1 ^ u) & ~new_ones;
            ones1 = new_ones;
        } else {
            i64 new_ones = (ones0 ^ u) & ~twos0;
            twos0 = (twos0 ^ u) & ~new_ones;
            ones0 = new_ones;
        }
    }
    i64 part0 = to_signed32(ones0 | twos0);
    i64 part1 = to_signed32(ones1 | twos1);
    if (a_in_one) {
        out[0] = part1;
        out[1] = part0;
    } else {
        out[0] = part0;
        out[1] = part1;
    }
}

static i64 value(i64 i, i64 c) {
    return i * 100003 - 500000000 + 17 * c;
}

int main(void) {
    i64 check = 0;
    i64 nums[30000];
    for (i64 c = 0; c < 200; c++) {
        nums[0] = -1500000000 + c;
        nums[1] = 1500000000 - c;
        nums[2] = 1500000000 - c;
        i64 pos = 3;
        for (i64 i = 0; i < 9999; i++) {
            nums[pos++] = value(i, c);
            nums[pos++] = value((i + 3333) % 9999, c);
            nums[pos++] = value((i + 6666) % 9999, c);
        }
        i64 got[2];
        once_twice(nums, 30000, got);
        check = (check * 131 + 3) % 1000000007;
        for (i64 i = 0; i < 2; i++) {
            check = (check * 131
                + (got[i] & 4294967295LL)
                    % 1000000007) % 1000000007;
        }
    }
    printf("200 cases: checksum %lld\n", check);
    return 0;
}

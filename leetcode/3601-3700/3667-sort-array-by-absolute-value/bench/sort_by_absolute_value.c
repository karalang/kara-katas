/*
 * Bench for LeetCode #3667: the star arm on
 * 20000 cases generated in the loop. The
 * LCG seeded 3667 -- state = (state *
 * 1103515245 + 12345) % 2147483648 --
 * continues across cases, and each case is
 * 100 elements (the reported length
 * ceiling), each element state % 201 - 100
 * after one LCG step, so values span the
 * whole reported -100..100 range and sign
 * ties are frequent. Each case is sorted by
 * the canonical key (abs(x), x) -- absolute
 * value ascending, ties to the smaller
 * value -- and every output element x folds
 * into the sink as check = (check * 131 +
 * (x + 100)) % 1000000007. Generation is
 * inside the timed region for every
 * implementation. Prints "20000 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static int cmp_abs_value(const void *pa,
        const void *pb) {
    i64 a = *(const i64 *)pa;
    i64 b = *(const i64 *)pb;
    i64 aa = a < 0 ? -a : a;
    i64 ab = b < 0 ? -b : b;
    if (aa != ab) return aa < ab ? -1 : 1;
    if (a != b) return a < b ? -1 : 1;
    return 0;
}

int main(void) {
    i64 state = 3667;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        i64 nums[100];
        for (i64 i = 0; i < 100; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 201 - 100;
        }
        qsort(nums, 100, sizeof(i64),
            cmp_abs_value);
        for (i64 i = 0; i < 100; i++) {
            check = (check * 131
                + (nums[i] + 100))
                % 1000000007;
        }
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

/*
 * Bench for LeetCode #3684: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3684 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 100 elements (the
 * constraint ceiling), each element state % 100
 * + 1 after one LCG step, so values span 1..100
 * and duplicates are frequent. Each case takes
 * its 25 largest distinct values in descending
 * order -- sort, dedup, reverse, take 25 -- and
 * every output element x folds into the sink as
 * check = (check * 131 + x) % 1000000007.
 * Generation is inside the timed region for
 * every implementation. Prints "20000 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static int cmp_i64(const void *pa,
        const void *pb) {
    i64 a = *(const i64 *)pa;
    i64 b = *(const i64 *)pb;
    if (a != b) return a < b ? -1 : 1;
    return 0;
}

int main(void) {
    i64 state = 3684;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        i64 nums[100];
        for (i64 i = 0; i < 100; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 100 + 1;
        }
        qsort(nums, 100, sizeof(i64),
            cmp_i64);
        i64 m = 0;
        for (i64 i = 0; i < 100; i++) {
            if (m == 0 || nums[i] != nums[m - 1])
                nums[m++] = nums[i];
        }
        for (i64 i = 0; i < m / 2; i++) {
            i64 tmp = nums[i];
            nums[i] = nums[m - 1 - i];
            nums[m - 1 - i] = tmp;
        }
        if (m > 25) m = 25;
        for (i64 i = 0; i < m; i++) {
            check = (check * 131 + nums[i])
                % 1000000007;
        }
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

// LeetCode #3550 bench -- C: the star
// arm (first index whose value's digit
// sum equals it, else -1) on 60000
// arrays of length 100 generated in
// the loop from the LCG (seed 3550).
// Each case draws a kind first, then
// 100 values in 0..1000; a value in
// the first 28 positions that would
// match its index is bumped by one
// (mod 1001), so the first 28
// positions never match, and indices
// past 27 never can (digit sums are
// at most 27). When the kind draw is
// 0 mod 10 a 999 is planted at index
// 27, the latest possible match; the
// other nine cases in ten scan the
// whole array and answer -1.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 2) % 1000000007.

#include <stdio.h>

static long long digit_sum(long long x) {
    long long total = 0;
    while (x > 0) {
        total += x % 10;
        x /= 10;
    }
    return total;
}

static long long smallest_index(
        const long long *nums, long long n) {
    for (long long i = 0; i < n; i++) {
        if (digit_sum(nums[i]) == i)
            return i;
    }
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3550;
    long long check = 0;
    static long long nums[100];
    for (long long c = 0; c < 60000; c++) {
        long long kind =
            next_random(&seed) % 10;
        for (long long i = 0; i < 100; i++) {
            long long v =
                next_random(&seed) % 1001;
            if (i < 28 && digit_sum(v) == i)
                v = (v + 1) % 1001;
            nums[i] = v;
        }
        if (kind == 0) nums[27] = 999;
        long long got =
            smallest_index(nums, 100);
        check = (check * 131 + got + 2)
            % 1000000007LL;
    }
    printf("60000 cases: checksum %lld\n",
           check);
    return 0;
}

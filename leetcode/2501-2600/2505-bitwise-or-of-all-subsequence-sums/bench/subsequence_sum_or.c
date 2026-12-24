/* LeetCode #2505 bench -- C: the star arm (set-bit counts
   with pair carries) on 100 random cases from the LCG:
   1..32768 elements each, values 0..1000000000 built from two
   LCG draws (the high draw shifted up 15 bits, OR the low
   draw, modulo 1000000001). The array lives in a fixed buffer
   where the others allocate a vector per case. */
#include <stdio.h>

static long long subsequence_sum_or(const long long *nums, long long n) {
    long long counts[64] = {0};
    for (long long i = 0; i < n; i++) {
        long long v = nums[i];
        while (v != 0) {
            counts[__builtin_ctzll((unsigned long long)v)] += 1;
            v &= v - 1;
        }
    }
    long long ans = 0;
    for (int bit = 0; bit < 63; bit++) {
        if (counts[bit] > 0) ans |= 1LL << bit;
        counts[bit + 1] += counts[bit] / 2;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2505;
    long long check = 0;
    static long long nums[32768];
    for (int c = 0; c < 100; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        for (long long i = 0; i < n; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            nums[i] = ((hi << 15) | lo) % 1000000001;
        }
        long long got = subsequence_sum_or(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}

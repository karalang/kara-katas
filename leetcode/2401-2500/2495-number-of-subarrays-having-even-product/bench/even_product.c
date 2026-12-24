/* LeetCode #2495 bench -- C: the star arm (total subarrays
   minus the all-odd runs) on 100 random cases from the LCG:
   1..32768 elements each, values 1..32768 (the LCG output
   range, shifted by one). The array lives in a fixed buffer
   where the others allocate a vector per case. */
#include <stdio.h>

static long long even_product(const long long *nums, long long n) {
    long long odd_subarrays = 0;
    long long run = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] % 2 != 0) {
            run += 1;
        } else {
            odd_subarrays += run * (run + 1) / 2;
            run = 0;
        }
    }
    odd_subarrays += run * (run + 1) / 2;
    return n * (n + 1) / 2 - odd_subarrays;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2495;
    long long check = 0;
    static long long nums[32768];
    for (int c = 0; c < 100; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed);
        }
        long long got = even_product(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}

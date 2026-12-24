/* LeetCode #2340 bench -- C: the star arm (one pass for the
   first minimum and last maximum, crossing saves one swap) on
   20000 random cases from the LCG: length 1..100, values 1..100. */
#include <stdio.h>

static long long minimum_swaps(long long *nums, long long n) {
    if (n == 0) return 0;
    long long lo = nums[0], hi = nums[0];
    long long first_min = 0, last_max = 0;
    for (long long i = 1; i < n; i++) {
        if (nums[i] < lo) {
            lo = nums[i];
            first_min = i;
        }
        if (nums[i] >= hi) {
            hi = nums[i];
            last_max = i;
        }
    }
    long long ans = first_min + (n - 1 - last_max);
    if (first_min > last_max) ans -= 1;
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2340;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        long long n = 1 + next_random(&seed) % 100;
        long long nums[100];
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 100;
        }
        long long got = minimum_swaps(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}

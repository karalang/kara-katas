/* LeetCode #2393 bench -- C: the star arm (ending-run scan)
   on 2000 random cases from the LCG: 1..1000 elements each,
   values 1..32768 (the LCG output range, capped at 10^6).
   The array lives in a fixed stack buffer where the others
   allocate a vector per case. */
#include <stdio.h>

static long long count_subarrays(const long long *nums, long long n) {
    long long total = 0;
    long long run = 0;
    long long prev = 0;
    int have_prev = 0;
    for (long long i = 0; i < n; i++) {
        long long x = nums[i];
        run = (have_prev && x > prev) ? run + 1 : 1;
        total += run;
        prev = x;
        have_prev = 1;
    }
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2393;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long nums[1000];
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 1000000;
        }
        long long got = count_subarrays(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

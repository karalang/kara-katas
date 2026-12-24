/* LeetCode #2436 bench -- C: the star arm (greedy, cut as
   late as possible) on 2000 random cases from the LCG:
   1..1000 elements each, values 2..32769 (the LCG output
   range, capped at 10^9). The array lives in a fixed stack
   buffer where the others allocate a vector per case. */
#include <stdio.h>

static long long gcd_ll(long long a, long long b) {
    while (b != 0) {
        long long r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static long long minimum_splits(const long long *nums, long long n) {
    if (n == 0) return 0;
    long long parts = 1;
    long long g = nums[0];
    if (g == 1) return -1;
    for (long long i = 1; i < n; i++) {
        long long h = gcd_ll(g, nums[i]);
        if (h == 1) {
            if (nums[i] == 1) return -1;
            parts += 1;
            g = nums[i];
        } else {
            g = h;
        }
    }
    return parts;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2436;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long nums[1000];
        for (long long i = 0; i < n; i++) {
            nums[i] = 2 + next_random(&seed) % 999999999;
        }
        long long got = minimum_splits(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

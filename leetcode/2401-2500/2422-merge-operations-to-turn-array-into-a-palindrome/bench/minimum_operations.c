/* LeetCode #2422 bench -- C: the star arm (two pointers
   carrying segment sums) on 2000 random cases from the LCG:
   1..1000 elements each, values 1..32768 (the LCG output
   range, capped at 10^6). The array lives in a fixed stack
   buffer where the others allocate a vector per case. */
#include <stdio.h>

static long long minimum_operations(const long long *nums, long long n) {
    if (n == 0) return 0;
    long long i = 0;
    long long j = n - 1;
    long long left = nums[i];
    long long right = nums[j];
    long long ops = 0;
    while (i < j) {
        if (left == right) {
            i++;
            j--;
            if (i <= j) {
                left = nums[i];
                right = nums[j];
            }
        } else if (left < right) {
            i++;
            left += nums[i];
            ops++;
        } else {
            j--;
            right += nums[j];
            ops++;
        }
    }
    return ops;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2422;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long nums[1000];
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 1000000;
        }
        long long got = minimum_operations(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

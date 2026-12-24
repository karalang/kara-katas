// LeetCode #3542 bench -- C: the star arm
// (one pass with a monotonic increasing
// stack) on 4000 arrays of length 2000
// generated in the loop from the LCG (seed
// 3542): each step advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and takes
// the value seed % 100001, covering the full
// constraint range 0..=100000. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.
#include <stdio.h>

static long long min_operations(const long long *nums, long long n) {
    long long stack[2000];
    long long depth = 0;
    long long ops = 0;
    for (long long i = 0; i < n; i++) {
        long long x = nums[i];
        if (x == 0) {
            depth = 0;
            continue;
        }
        while (depth > 0 && stack[depth - 1] > x) {
            depth--;
        }
        if (depth == 0 || stack[depth - 1] < x) {
            stack[depth++] = x;
            ops++;
        }
    }
    return ops;
}

int main(void) {
    static long long nums[2000];
    long long seed = 3542;
    long long check = 0;
    for (long long c = 0; c < 4000; c++) {
        for (long long i = 0; i < 2000; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums[i] = seed % 100001;
        }
        check = (check * 131 + min_operations(nums, 2000)) % 1000000007;
    }
    printf("4000 random cases: checksum %lld\n", check);
    return 0;
}

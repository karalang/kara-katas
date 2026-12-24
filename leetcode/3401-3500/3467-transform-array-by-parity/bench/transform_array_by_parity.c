// LeetCode #3467 bench -- C: the star arm (count the
// evens, fill with 0s, overwrite the tail with 1s) on
// 100 random arrays of n = 100000 from the LCG, values
// in 1..1000 -- scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each output element.
#include <stdio.h>

#define N 100000

static void transform_array(const long long *nums, long long *out) {
    long long evens = 0;
    for (int i = 0; i < N; i++)
        if (nums[i] % 2 == 0) evens++;
    for (int i = 0; i < N; i++) out[i] = 0;
    for (long long i = evens; i < N; i++) out[i] = 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums[N];
    static long long out[N];
    long long seed = 3467;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 1000;
        transform_array(nums, out);
        for (int i = 0; i < N; i++)
            check = (check * 131 + out[i]) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}

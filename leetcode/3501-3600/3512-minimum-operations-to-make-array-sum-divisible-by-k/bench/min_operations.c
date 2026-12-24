// LeetCode #3512 bench -- C: the star arm (one
// pass totalling the array, then % k) on 2000
// random arrays of length 1000 (the constraint
// maximum) with values in 1..=1000 from the LCG
// (seed 3512); per case the 1000 values are
// drawn first and then k in 1..=100. Generation
// is inside the timed region. The checksum
// folds in every answer.
#include <stdio.h>

#define N 1000

static long long nums[N];

static long long min_operations(long long k) {
    long long total = 0;
    for (int i = 0; i < N; i++)
        total += nums[i];
    return total % k;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3512;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 1000;
        long long k = 1 + next_random(&seed) % 100;
        check = (check * 131 + min_operations(k)) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

// LeetCode #3523 bench -- C: the star arm
// (one pass carrying the running maximum,
// counting prefix records) on 100 arrays
// of length 200000 (the constraint
// maximum) with values in 1..=200000 from
// the LCG (seed 3523). Generation is
// inside the timed region. The checksum
// folds in each array's answer.
#include <stdio.h>

#define N 200000

static long long nums[N];

static long long make_non_decreasing(void) {
    long long best = 0;
    long long count = 0;
    for (int i = 0; i < N; i++) {
        if (nums[i] >= best) {
            best = nums[i];
            count++;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3523;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 200000;
        check = (check * 131 + make_non_decreasing())
            % 1000000007;
    }
    printf("100 arrays: checksum %lld\n", check);
    return 0;
}

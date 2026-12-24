// LeetCode #3205 bench -- C: the star arm (suffix-maximum
// greedy: one right-to-left pass accumulating the running
// maximum of nums[1..]) on 10000 random arrays from the LCG:
// 800..1200 values in 1..100000. The checksum folds in each
// array's score. Generation is inside the timed region, as in
// every mirror; the array lives in a fixed stack buffer where
// the other mirrors allocate a fresh Vec per case, which is
// C's usual small edge in this corpus.
#include <stdio.h>

static long long maximum_array_hopping_score_i(const long long *nums, long long n) {
    long long best = 0;
    long long total = 0;
    for (long long i = n - 1; i >= 1; i--) {
        if (nums[i] > best) best = nums[i];
        total += best;
    }
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3205;
    long long check = 0;
    long long nums[1200];
    for (int c = 0; c < 10000; c++) {
        long long n = 800 + next_random(&seed) % 401;
        for (long long i = 0; i < n; i++) {
            nums[i] = 1 + next_random(&seed) % 100000;
        }
        check = (check * 131 + maximum_array_hopping_score_i(nums, n)) % 1000000007;
    }
    printf("10000 random cases: checksum %lld\n", check);
    return 0;
}

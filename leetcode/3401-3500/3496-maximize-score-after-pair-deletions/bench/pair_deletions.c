// LeetCode #3496 bench -- C: the star arm
// (reverse thinking: total minus the minimum
// adjacent-pair sum, pair sums materialized) on 50
// random instances of n = 100000, values in
// -10000..=10000, from the LCG (seed 3496). n is
// even, so an adjacent pair survives; the total is
// a random walk of standard deviation ~1.8M
// against a minimum pair near -19000, so answers
// are large and sign-varying and the sink
// discriminates. Generation is inside the timed
// region. The checksum folds in each answer,
// residues folded back into range because answers
// can be negative.
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static long long nums[N];
static long long pairs[N - 1];

static long long max_score(void) {
    long long total = 0;
    for (int i = 0; i < N; i++) total += nums[i];
    if (N % 2 == 1) {
        long long best = nums[0];
        for (int i = 1; i < N; i++)
            if (nums[i] < best) best = nums[i];
        return total - best;
    }
    for (int i = 0; i + 1 < N; i++) pairs[i] = nums[i] + nums[i + 1];
    long long best = pairs[0];
    for (int i = 1; i + 1 < N; i++)
        if (pairs[i] < best) best = pairs[i];
    return total - best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3496;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = next_random(&seed) * 20001 / 32768 - 10000;
        check = ((check * 131 + max_score()) % 1000000007
                 + 1000000007)
                % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}

/* Bench for LeetCode #3736: the star
 * arm on 1000 cases generated in the
 * loop, each an array of length 5000
 * -- deliberately beyond the n <= 100
 * constraint, for timing, since at
 * constraint scale the closed form is
 * too fast to measure -- with values
 * uniform in 1..100 from the LCG
 * seeded 3736 (state = (state *
 * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536), continuing
 * across cases. Each case runs the
 * closed form max * n - sum;
 * generation is inside the timed
 * region for every implementation.
 * The sink folds each answer with
 * fold(check, ans) = ((check * 131 +
 * ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "1000 cases:
 * checksum N". */

#include <stdio.h>

static long long min_moves(
        const long long *nums, long long n) {
    if (n == 0)
        return 0;
    long long mx = nums[0];
    long long sum = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] > mx)
            mx = nums[i];
        sum += nums[i];
    }
    return mx * n - sum;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    static long long nums[5000];
    long long seed = 3736;
    long long check = 0;
    for (int c = 0; c < 1000; c++) {
        for (int i = 0; i < 5000; i++)
            nums[i] = 1 + next_random(&seed)
                % 100;
        check = ((check * 131
            + min_moves(nums, 5000))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("1000 cases: checksum %lld\n",
        check);
    return 0;
}

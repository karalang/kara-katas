/* Bench for LeetCode #3727: the star
 * arm on 1000 cases generated in the
 * loop, each an array of length 1000
 * with values (draw % 1601 - 800) * 50,
 * so in -40000..40000 in steps of 50,
 * from the LCG seeded 3727 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * sorts its 1000 squares and splits
 * them at the middle; generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * ((check * 131 + ans) % 1000000007 +
 * 1000000007) % 1000000007 and prints
 * "1000 cases: checksum N". */

#include <stdio.h>
#include <stdlib.h>

static int cmp_ll(const void *a,
        const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    if (x < y)
        return -1;
    if (x > y)
        return 1;
    return 0;
}

static long long max_alternating_sum(
        const long long *nums, int n) {
    long long *sq = malloc(
        sizeof(long long) * (size_t)n);
    for (int i = 0; i < n; i++)
        sq[i] = nums[i] * nums[i];
    qsort(sq, (size_t)n,
        sizeof(long long), cmp_ll);
    long long ans = 0;
    for (int i = 0; i < n; i++) {
        if (i < n / 2)
            ans -= sq[i];
        else
            ans += sq[i];
    }
    free(sq);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3727;
    long long check = 0;
    long long nums[1000];
    for (int c = 0; c < 1000; c++) {
        for (int t = 0; t < 1000; t++)
            nums[t] = (next_random(&seed)
                % 1601 - 800) * 50;
        check = ((check * 131
            + max_alternating_sum(nums, 1000))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("1000 cases: checksum %lld\n",
        check);
    return 0;
}

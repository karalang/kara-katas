/* Bench for LeetCode #3719: the star
 * arm on 40 cases generated in the
 * loop, each 500 values in 1..100000
 * from the LCG seeded 3719 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. The wide
 * value range keeps almost every value
 * distinct, so the distinct-even minus
 * distinct-odd difference walks and
 * the early stop cannot fire until
 * late; generation is inside the timed
 * region for every implementation.
 * Each window's seen set is an
 * open-addressing hash set (2048
 * slots, linear probing, -1 for
 * empty), reset for every left edge.
 * The sink folds each answer with
 * fold(check, ans) = (check * 131 +
 * ans) % 1000000007 and prints
 * "40 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 500
#define SLOTS 2048

/* Returns 1 if x was newly inserted. */
static int set_add(long long *set,
                   long long x) {
    unsigned i = (unsigned)(x * 2654435761LL)
        & (SLOTS - 1);
    while (set[i] != -1) {
        if (set[i] == x) return 0;
        i = (i + 1) & (SLOTS - 1);
    }
    set[i] = x;
    return 1;
}

static long long longest_balanced(
        long long *nums) {
    long long set[SLOTS];
    long long best = 0;
    for (int left = 0; left < N; left++) {
        if (N - left <= best) break;
        memset(set, -1, sizeof(set));
        long long diff = 0;
        for (int right = left; right < N;
             right++) {
            long long x = nums[right];
            if (set_add(set, x))
                diff += (x % 2 == 0) ? 1 : -1;
            if (diff == 0
                    && right - left + 1 > best)
                best = right - left + 1;
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3719;
    long long check = 0;
    long long nums[N];
    for (int c = 0; c < 40; c++) {
        for (int t = 0; t < N; t++)
            nums[t] = 1
                + next_random(&seed) % 100000;
        check = (check * 131
            + longest_balanced(nums))
            % 1000000007LL;
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

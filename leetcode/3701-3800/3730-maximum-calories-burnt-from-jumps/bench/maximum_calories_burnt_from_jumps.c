/* Bench for LeetCode #3730: the star arm
 * on 5000 cases generated in the
 * loop, each 128 block heights in
 * 1..100000, from the LCG seeded 3730
 * (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Each case sorts a copy and
 * alternates largest/smallest
 * remaining from the ground;
 * generation is inside the timed
 * region for every implementation.
 * The sink folds each answer with
 * fold(check, ans) = ((check * 131 +
 * ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "5000 cases:
 * checksum N". */

#include <stdio.h>
#include <stdlib.h>

static int cmp_ll(const void *x,
        const void *y) {
    long long a = *(const long long *)x;
    long long b = *(const long long *)y;
    if (a < b) return -1;
    if (a > b) return 1;
    return 0;
}

static long long max_calories_burnt(
        long long *a, long long n) {
    qsort(a, (size_t)n, sizeof(long long),
        cmp_ll);
    long long lo = 0, hi = n - 1;
    long long prev = 0, total = 0;
    int take_max = 1;
    while (lo <= hi) {
        long long cur;
        if (take_max) {
            cur = a[hi--];
        } else {
            cur = a[lo++];
        }
        long long diff = prev - cur;
        total += diff * diff;
        prev = cur;
        take_max = !take_max;
    }
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3730;
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        long long heights[128];
        for (int t = 0; t < 128; t++)
            heights[t] = 1
                + next_random(&seed) % 100000;
        check = ((check * 131
            + max_calories_burnt(heights, 128))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("5000 cases: checksum %lld\n",
        check);
    return 0;
}

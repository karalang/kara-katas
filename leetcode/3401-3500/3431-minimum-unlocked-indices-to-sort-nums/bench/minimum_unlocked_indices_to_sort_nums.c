// LeetCode #3431 bench -- C: the star arm (the two
// gate intervals; C has no position / rposition, so
// the endpoints and the tally are index loops) on
// 200 arrays from the LCG, each 25000 values --
// 1/2 in the first half, 2/3 in the second, so no
// 3 sits before a 1 and every answer is a real
// count -- with random locked bits. The checksum
// folds in each answer. Generation is inside the
// timed region.
#include <stdio.h>
#include <stdlib.h>

static long long min_unlocked_indices(const long long *nums,
                                      const long long *locked,
                                      long long n) {
    long long first2 = n, last1 = -1, first3 = n, last2 = -1;
    for (long long i = 0; i < n; i++) {
        if (nums[i] == 2 && first2 == n) {
            first2 = i;
        }
        if (nums[i] == 1) {
            last1 = i;
        }
        if (nums[i] == 3 && first3 == n) {
            first3 = i;
        }
        if (nums[i] == 2) {
            last2 = i;
        }
    }
    if (first3 < last1) {
        return -1;
    }
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        if (locked[i] == 1 &&
            ((i >= first2 && i < last1) || (i >= first3 && i < last2))) {
            ans++;
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3431;
    long long check = 0;
    long long *nums = malloc(25000 * sizeof(long long));
    long long *locked = malloc(25000 * sizeof(long long));
    for (int q = 0; q < 200; q++) {
        for (int i = 0; i < 25000; i++) {
            if (i < 12500) {
                nums[i] = 1 + next_random(&seed) % 2;
            } else {
                nums[i] = 2 + next_random(&seed) % 2;
            }
            locked[i] = next_random(&seed) % 2;
        }
        long long got = min_unlocked_indices(nums, locked, 25000);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    free(locked);
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

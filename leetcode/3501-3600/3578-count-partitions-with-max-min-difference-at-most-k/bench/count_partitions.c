/* * Bench for LeetCode #3578: the star arm on 40
 * cases of n = 50000 with k = 50, generated in
 * the loop from the LCG (seed 3578, continuing
 * across cases): each value is 1 + draw % 100,
 * so values lie in 1..100 and the sliding
 * window stays wide against k = 50. Generation
 * is inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + got % 1000000007)
 * % 1000000007 and prints "40 cases: checksum
 * N". */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 count_partitions(const i64 *nums, i64 n,
                            i64 k) {
    i64 *pref = malloc(sizeof(i64) * (size_t)(n + 1));
    i64 *minq = malloc(sizeof(i64) * (size_t)n);
    i64 *maxq = malloc(sizeof(i64) * (size_t)n);
    pref[0] = 1;
    i64 min_head = 0, min_tail = 0;
    i64 max_head = 0, max_tail = 0;
    i64 left = 0;
    i64 dp = 0;
    for (i64 i = 0; i < n; i++) {
        while (min_tail > min_head
                && nums[minq[min_tail - 1]] >= nums[i]) {
            min_tail--;
        }
        minq[min_tail++] = i;
        while (max_tail > max_head
                && nums[maxq[max_tail - 1]] <= nums[i]) {
            max_tail--;
        }
        maxq[max_tail++] = i;
        while (nums[maxq[max_head]]
                - nums[minq[min_head]] > k) {
            if (minq[min_head] == left) {
                min_head++;
            }
            if (maxq[max_head] == left) {
                max_head++;
            }
            left++;
        }
        dp = pref[i];
        if (left > 0) {
            dp -= pref[left - 1];
        }
        dp %= 1000000007LL;
        if (dp < 0) {
            dp += 1000000007LL;
        }
        pref[i + 1] = (pref[i] + dp) % 1000000007LL;
    }
    free(pref);
    free(minq);
    free(maxq);
    return dp;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3578;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 50000);
    for (int c = 0; c < 40; c++) {
        for (int i = 0; i < 50000; i++) {
            nums[i] = 1 + next_random(&seed) % 100;
        }
        i64 got = count_partitions(nums, 50000, 50);
        check = (check * 131 + got % 1000000007LL)
            % 1000000007LL;
    }
    free(nums);
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

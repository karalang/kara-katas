// LeetCode #3434 bench -- C: the star arm (one
// sweep, cnt[v] = max(cnt[v], cnt[k]) + 1 at each
// v != k, best gain recorded as cnt[v] - cnt[k])
// on 200 arrays from the LCG, each 25000 values in
// 1..5 with k in 1..5 drawn first, so source
// values compete and copies of k are lost inside
// converting subarrays. The checksum folds in each
// answer. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long max_frequency(const long long *nums, long long n,
                               long long k) {
    long long cnt[51] = {0};
    long long best_gain = 0;
    for (long long i = 0; i < n; i++) {
        long long v = nums[i];
        if (v == k) {
            cnt[k]++;
        } else {
            long long base = cnt[v] > cnt[k] ? cnt[v] : cnt[k];
            cnt[v] = base + 1;
            long long gain = cnt[v] - cnt[k];
            if (gain > best_gain) {
                best_gain = gain;
            }
        }
    }
    return cnt[k] + best_gain;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3434;
    long long check = 0;
    long long *nums = malloc(25000 * sizeof(long long));
    for (int q = 0; q < 200; q++) {
        long long k = 1 + next_random(&seed) % 5;
        for (int i = 0; i < 25000; i++) {
            nums[i] = 1 + next_random(&seed) % 5;
        }
        long long got = max_frequency(nums, 25000, k);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    printf("200 queries: checksum %lld\n", check);
    return 0;
}

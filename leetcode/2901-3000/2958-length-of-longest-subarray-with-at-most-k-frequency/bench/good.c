// LeetCode #2958: Length of Longest Subarray With at Most K Frequency --
// C mirror of good.kara (★): a sliding window with counts, the left end
// moving in while the newest number is over k. The numbers here are 1
// to 1000, so the counts are a table, not a hash map.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 60, ROUNDS = 3, N = 100000 };

static int64_t max_subarray_length(const int64_t *nums, int64_t n, int64_t k) {
    static int64_t counts[1001];
    memset(counts, 0, sizeof counts);
    int64_t left = 0, best = 0;
    for (int64_t right = 0; right < n; right++) {
        int64_t x = nums[right];
        counts[x]++;
        while (counts[x] > k) {
            counts[nums[left]]--;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}

static int64_t seed = 2958;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t *nums = malloc((size_t)COUNT * N * sizeof *nums);
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) nums[(size_t)c * N + i] = 1 + next_random() % 1000;
        ks[c] = 1 + next_random() % 5;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_subarray_length(nums + (size_t)c * N, N, ks[c]) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(nums);
    return 0;
}

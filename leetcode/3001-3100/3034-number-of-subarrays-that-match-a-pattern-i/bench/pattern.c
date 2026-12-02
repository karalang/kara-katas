// LeetCode #3034: Number of Subarrays That Match a Pattern I -- the
// bench twin of pattern.kara: every start tried, and each step of the
// pattern checked against the step between the two heights it covers,
// stopping at the first mismatch.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t count_matching_subarrays(const int64_t *nums, int n, const int64_t *pattern, int m) {
    int64_t count = 0;
    for (int i = 0; i < n - m; i++) {
        int matches = 1;
        for (int k = 0; k < m; k++) {
            int64_t a = nums[i + k], b = nums[i + k + 1];
            int fits = pattern[k] == 1 ? b > a : pattern[k] == 0 ? b == a : b < a;
            if (!fits) {
                matches = 0;
                break;
            }
        }
        if (matches)
            count++;
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 100000, SIZE = 100 };
    const int64_t rounds = 5;
    int64_t *nums = malloc(sizeof(int64_t) * COUNT * SIZE);
    static int64_t pats[COUNT][6];
    static int lens[COUNT];
    int64_t seed = 3034;
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < SIZE; i++)
            nums[(size_t)c * SIZE + i] = 1 + next_random(&seed) % 3;
        lens[c] = 1 + next_random(&seed) % 6;
        for (int k = 0; k < lens[c]; k++)
            pats[c][k] = next_random(&seed) % 3 - 1;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + count_matching_subarrays(nums + (size_t)c * SIZE, SIZE, pats[c], lens[c]) + round) % 1000000007;
    printf("%d cases of %d heights, %lld rounds: checksum %lld\n", COUNT, SIZE, (long long)rounds, (long long)check);
    free(nums);
    return 0;
}

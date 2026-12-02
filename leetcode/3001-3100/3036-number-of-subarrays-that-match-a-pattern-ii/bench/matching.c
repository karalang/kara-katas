// LeetCode #3036: Number of Subarrays That Match a Pattern II -- the
// bench twin of matching.kara: Knuth-Morris-Pratt over the signs of the
// steps, the pattern's failure table built once, the matched length
// falling back through it on a mismatch.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t sign(int64_t x) { return (x > 0) - (x < 0); }

static int64_t count_matching_subarrays(const int64_t *nums, int64_t n, const int64_t *pattern, int64_t m) {
    int64_t fail[16];
    int64_t k = 0;
    fail[0] = 0;
    for (int64_t i = 1; i < m; i++) {
        while (k > 0 && pattern[i] != pattern[k])
            k = fail[k - 1];
        if (pattern[i] == pattern[k])
            k++;
        fail[i] = k;
    }
    int64_t count = 0;
    k = 0;
    for (int64_t i = 1; i < n; i++) {
        int64_t s = sign(nums[i] - nums[i - 1]);
        while (k > 0 && (k == m || s != pattern[k]))
            k = fail[k - 1];
        if (s == pattern[k])
            k++;
        if (k == m)
            count++;
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 10, SIZE = 1000000 };
    const int64_t rounds = 10;
    int64_t *nums = malloc(sizeof(int64_t) * COUNT * SIZE);
    int64_t pats[COUNT][16], lens[COUNT];
    int64_t seed = 3036;
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < SIZE; i++)
            nums[(size_t)c * SIZE + i] = 1 + next_random(&seed) % 3;
        lens[c] = 3 + next_random(&seed) % 8;
        for (int64_t k = 0; k < lens[c]; k++)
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

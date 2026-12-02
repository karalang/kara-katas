// LeetCode #3162 -- the ★ arm in C: every pair tried, good when nums1[i]
// is a multiple of nums2[j] k.
#include <stdint.h>
#include <stdio.h>

#define CASES 40000

static int64_t number_of_pairs(const int64_t *nums1, int n, const int64_t *nums2, int m, int64_t k) {
    int64_t good = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            if (nums1[i] % (nums2[j] * k) == 0) good++;
    return good;
}

static int64_t seed = 3162;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t nums1[CASES][50], nums2[CASES][50], ks[CASES];
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < 50; i++) nums1[c][i] = 1 + next_random() % 50;
        for (int i = 0; i < 50; i++) nums2[c][i] = 1 + next_random() % 50;
        ks[c] = 1 + next_random() % 4;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t pairs = number_of_pairs(nums1[c], 50, nums2[c], 50, ks[c]);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    printf("40000 cases of 50 and 50 values: %lld good pairs, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

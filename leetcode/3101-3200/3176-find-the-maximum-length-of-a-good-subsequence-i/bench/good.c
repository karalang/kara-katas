// Mirror of good.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long max_ll(long long a, long long b) { return a > b ? a : b; }

static long long maximum_length(const long long *nums, int n, int k) {
    long long *longest = malloc(sizeof(long long) * n * (k + 1));
    for (int i = 0; i < n * (k + 1); i++) longest[i] = 1;
    long long best = 0;
    for (int i = 0; i < n; i++) {
        for (int c = 0; c <= k; c++) {
            for (int p = 0; p < i; p++) {
                if (nums[p] == nums[i]) {
                    longest[i * (k + 1) + c] = max_ll(longest[i * (k + 1) + c], longest[p * (k + 1) + c] + 1);
                } else if (c > 0) {
                    longest[i * (k + 1) + c] = max_ll(longest[i * (k + 1) + c], longest[p * (k + 1) + c - 1] + 1);
                }
            }
        }
        best = max_ll(best, longest[i * (k + 1) + k]);
    }
    free(longest);
    return best;
}

int main(void) {
    long long seed = 3176;
    static long long arrays[12][500];
    for (int t = 0; t < 12; t++) {
        long long spread = 2 + 5 * t;
        for (int i = 0; i < 500; i++) arrays[t][i] = next_random(&seed) % spread;
    }
    long long total = 0, check = 0;
    for (int t = 0; t < 12; t++) {
        long long best = maximum_length(arrays[t], 500, 25);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    printf("12 arrays of 500 values, k = 25: length sum %lld, checksum %lld\n", total, check);
    return 0;
}

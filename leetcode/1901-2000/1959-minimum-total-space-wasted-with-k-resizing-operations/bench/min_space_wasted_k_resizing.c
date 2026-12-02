// LeetCode #1959 bench: ten lists of 200 random counts up to 10^6 built
// once, then 400 calls of the ★ arm, each on the list and with the 1 to 25
// resizes the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

// `best[j][i]` is the least waste over the first `i` times in `j`
// stretches, the last stretch grown backward with its largest and sum
static int64_t min_space_wasted_k_resizing(const int64_t *nums, int n, int k) {
    const int64_t unreachable = INT64_MAX;
    int64_t *best = malloc((size_t)(k + 2) * (n + 1) * sizeof(int64_t));
    for (int x = 0; x < (k + 2) * (n + 1); x++) best[x] = unreachable;
#define B(j, i) best[(j) * (n + 1) + (i)]
    B(0, 0) = 0;
    for (int j = 1; j < k + 2; j++) {
        for (int i = 1; i < n + 1; i++) {
            int64_t largest = 0, sum = 0;
            int l = i;
            while (l > 0) {
                l--;
                if (nums[l] > largest) largest = nums[l];
                sum += nums[l];
                if (B(j - 1, l) != unreachable) {
                    int64_t w = B(j - 1, l) + largest * (i - l) - sum;
                    if (w < B(j, i)) B(j, i) = w;
                }
            }
        }
    }
    int64_t answer = unreachable;
    for (int j = 1; j < k + 2; j++) {
        if (B(j, n) < answer) answer = B(j, n);
    }
#undef B
    free(best);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1959;
    int64_t lists[10][200];
    for (int t = 0; t < 10; t++) {
        for (int i = 0; i < 200; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            lists[t][i] = 1 + (a * 32768 + b) % 1000000;
        }
    }
    int64_t check = 0;
    for (int c = 0; c < 400; c++) {
        int k = 1 + check % 25;
        check = (check * 31 + min_space_wasted_k_resizing(lists[check % 10], 200, k)) % 1000000007;
    }
    printf("400 calls: checksum %lld\n", (long long)check);
    return 0;
}

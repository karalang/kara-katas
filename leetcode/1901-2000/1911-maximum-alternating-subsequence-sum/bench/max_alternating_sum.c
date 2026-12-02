// LeetCode #1911: Maximum Alternating Subsequence Sum --
// the bench in C: the ★ arm over 1000 calls, as max_alternating_sum.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t max_alternating_sum(const int64_t *nums, int n) {
    int64_t even = 0, odd = 0;
    for (int i = 0; i < n; i++) {
        int64_t x = nums[i];
        int64_t next_even = even > odd + x ? even : odd + x;
        int64_t next_odd = odd > even - x ? odd : even - x;
        even = next_even;
        odd = next_odd;
    }
    return even;
}

static int64_t seed = 1911;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t lists[20][100000];

int main(void) {
    for (int t = 0; t < 20; t++)
        for (int k = 0; k < 100000; k++) lists[t][k] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t i = 0; i < 1000; i++) {
        int64_t best = max_alternating_sum(lists[(check + i) % 20], 100000);
        check = (check * 31 + best) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}

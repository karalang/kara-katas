// LeetCode #1913: Maximum Product Difference Between Two Pairs --
// the bench in C: the ★ arm over 10000 calls, as max_product_difference.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t max_product_difference(const int64_t *nums, int n) {
    int64_t big1 = 0, big2 = 0, small1 = INT64_MAX, small2 = INT64_MAX;
    for (int i = 0; i < n; i++) {
        int64_t x = nums[i];
        if (x > big1) { big2 = big1; big1 = x; }
        else if (x > big2) big2 = x;
        if (x < small1) { small2 = small1; small1 = x; }
        else if (x < small2) small2 = x;
    }
    return big1 * big2 - small1 * small2;
}

static int64_t seed = 1913;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t lists[20][10000];

int main(void) {
    for (int t = 0; t < 20; t++)
        for (int k = 0; k < 10000; k++) lists[t][k] = 1 + next_random() % 10000;
    int64_t check = 0;
    for (int64_t i = 0; i < 10000; i++) {
        int64_t best = max_product_difference(lists[(check + i) % 20], 10000);
        check = (check * 31 + best) % 1000000007;
    }
    printf("10000 calls: checksum %lld\n", (long long)check);
    return 0;
}

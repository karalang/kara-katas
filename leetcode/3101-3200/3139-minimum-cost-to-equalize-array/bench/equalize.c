// LeetCode #3139 -- the ★ arm in C: every final value t from the maximum
// to twice it is priced, pairs as many as the widest share allows, when
// pairs pay off at all.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t cost_at(int64_t t, int64_t n, int64_t low, int64_t deficit, int64_t cost1, int64_t cost2) {
    int64_t total = deficit + n * t;
    int64_t widest = t - low;
    if (2 * widest > total) {
        int64_t pairs = total - widest;
        return pairs * cost2 + (widest - pairs) * cost1;
    }
    return total / 2 * cost2 + total % 2 * cost1;
}

static int64_t min_cost_to_equalize_array(const int64_t *nums, int64_t n, int64_t cost1, int64_t cost2) {
    const int64_t m = 1000000007;
    int64_t high = nums[0], low = nums[0], sum = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] > high) high = nums[i];
        if (nums[i] < low) low = nums[i];
        sum += nums[i];
    }
    int64_t deficit = -sum;
    if (n <= 2 || 2 * cost1 <= cost2) return (deficit + n * high) % m * cost1 % m;
    int64_t best = INT64_MAX;
    for (int64_t t = high; t <= 2 * high; t++) {
        int64_t c = cost_at(t, n, low, deficit, cost1, cost2);
        if (c < best) best = c;
    }
    return best % m;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t draw(int64_t top, int64_t *seed) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return 1 + (a * 32768 + b) % top;
}

int main(void) {
    const int64_t spreads[6] = {10, 100, 1000, 10000, 100000, 1000000};
    int64_t seed = 3139;
    int64_t *nums[6], cost1[6], cost2[6];
    for (int k = 0; k < 6; k++) {
        nums[k] = malloc(100000 * sizeof(int64_t));
        for (int i = 0; i < 100000; i++) nums[k][i] = 1000000 - draw(spreads[k], &seed) + 1;
        cost1[k] = draw(1000000, &seed);
        cost2[k] = cost1[k] + draw(cost1[k], &seed) - 1;
    }
    int64_t check = 0;
    for (int r = 0; r < 3; r++)
        for (int k = 0; k < 6; k++)
            check = (check * 31 + min_cost_to_equalize_array(nums[k], 100000, cost1[k], cost2[k])) % 1000000007;
    printf("6 arrays of 100000 values, 3 rounds: checksum %lld\n", (long long)check);
    for (int k = 0; k < 6; k++) free(nums[k]);
    return 0;
}

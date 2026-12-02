// LeetCode #1862: Sum of Floored Pairs -- the bench in C: the ★ arm over 60
// calls on 10 lists of 10^5 numbers up to 10^5, built once, each call's
// list drawn from the checksum so far. Each call is handed a pointer to
// the list, not a copy.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t sum_of_floored_pairs(const int64_t *nums, int64_t n) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > top) top = nums[i];
    int64_t *count = calloc((size_t)(top + 1), sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) count[nums[i]]++;
    int64_t *below = calloc((size_t)(top + 2), sizeof(int64_t));
    for (int64_t v = 0; v <= top; v++) below[v + 1] = below[v] + count[v];
    int64_t total = 0;
    for (int64_t d = 1; d <= top; d++) {
        if (count[d] == 0) continue;
        for (int64_t k = 1; k * d <= top; k++) {
            int64_t hi = k * d + d < top + 1 ? k * d + d : top + 1;
            total = (total + count[d] * k % 1000000007 * (below[hi] - below[k * d])) % 1000000007;
        }
    }
    free(count);
    free(below);
    return total;
}

static int64_t seed = 1862;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t high = next_random();
    return high * 32768 + next_random();
}

static int64_t lists[10][100000];

int main(void) {
    for (int l = 0; l < 10; l++)
        for (int i = 0; i < 100000; i++) lists[l][i] = 1 + wide_random() % 100000;
    int64_t check = 0;
    for (int64_t call = 0; call < 60; call++)
        check = (check * 31 + sum_of_floored_pairs(lists[(check * 7 + call) % 10], 100000)) % 1000000007;
    printf("60 calls: checksum %lld\n", (long long)check);
    return 0;
}

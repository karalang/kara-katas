// LeetCode #2926: Maximum Balanced Subsequence Sum -- the bench's C
// mirror (see balanced.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2926;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t max_i64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t max_balanced_subsequence_sum(const int64_t *nums, int64_t n) {
    int64_t largest = nums[0];
    for (int64_t i = 1; i < n; i++) largest = max_i64(largest, nums[i]);
    if (largest <= 0) return largest;
    int64_t *keys = malloc(sizeof(int64_t) * n);
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) keys[i] = sorted[i] = nums[i] - i;
    qsort(sorted, (size_t)n, sizeof(int64_t), cmp_i64);
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++)
        if (m == 0 || sorted[m - 1] != sorted[i]) sorted[m++] = sorted[i];
    int64_t *tree = calloc((size_t)m + 1, sizeof(int64_t));
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] <= 0) continue;
        // the number of distinct keys no larger than this one
        int64_t lo = 0, hi = m;
        while (lo < hi) {
            int64_t mid = (lo + hi) / 2;
            if (sorted[mid] <= keys[i]) lo = mid + 1;
            else hi = mid;
        }
        int64_t rank = lo, before = 0;
        for (int64_t r = rank; r > 0; r -= r & -r) before = max_i64(before, tree[r]);
        int64_t here = nums[i] + before;
        best = max_i64(best, here);
        for (int64_t w = rank; w <= m; w += w & -w) tree[w] = max_i64(tree[w], here);
    }
    free(keys);
    free(sorted);
    free(tree);
    return best;
}

int main(void) {
    enum { COUNT = 30, ROUNDS = 3, N = 100000 };
    const int64_t tops[2] = {1000, 1000000000};
    int64_t *nums = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t top = tops[c % 2], slope = c % 3;
        for (int64_t i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t x = (hi * 32768 + next_random()) % (2 * top + 1) - top + slope * i;
            nums[(int64_t)c * N + i] = x < 1000000000 ? x : 1000000000;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t best = max_balanced_subsequence_sum(nums + (int64_t)c * N, N);
            check = (check * 31 + best % 1000000007 + 1000000007 + round) % 1000000007;
        }
    printf("%d arrays of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(nums);
    return 0;
}

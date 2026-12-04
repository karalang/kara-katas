// LeetCode #3318 -- the bench, in C, the same as xsum.kara: each window
// on its own, a count for each value from 1 to 50, the values that
// occur sorted by count and then by value, both falling, and the first
// x of them summed as value times count. The pairs are sorted with
// qsort, falling.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int64_t count, value; } Pair;

static int falling(const void *a, const void *b) {
    const Pair *p = a, *q = b;
    if (p->count != q->count) return p->count < q->count ? 1 : -1;
    if (p->value != q->value) return p->value < q->value ? 1 : -1;
    return 0;
}

static int64_t find_x_sum(const int64_t *nums, int64_t n, int64_t k, int64_t x, int64_t *sums) {
    int64_t windows = n - k + 1;
    for (int64_t start = 0; start < windows; start++) {
        int64_t count[51];
        memset(count, 0, sizeof count);
        for (int64_t i = start; i < start + k; i++) count[nums[i]]++;
        Pair present[50];
        int64_t len = 0;
        for (int64_t v = 1; v <= 50; v++) {
            if (count[v] > 0) {
                present[len].count = count[v];
                present[len].value = v;
                len++;
            }
        }
        qsort(present, (size_t)len, sizeof(Pair), falling);
        int64_t sum = 0;
        for (int64_t i = 0; i < x && i < len; i++) sum += present[i].count * present[i].value;
        sums[start] = sum;
    }
    return windows;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

#define CASES 50000

int main(void) {
    // 50000 arrays of 50 numbers, the constraints' most, each from 1 to a
    // top drawn from 1 to 50, with k from 1 to 50 and x from 1 to k, all
    // drawn before any is answered
    int64_t seed = 3318;
    int64_t (*nums)[50] = malloc(sizeof(int64_t[50]) * CASES);
    int64_t *ks = malloc(sizeof(int64_t) * CASES), *xs = malloc(sizeof(int64_t) * CASES);
    for (int c = 0; c < CASES; c++) {
        int64_t top = 1 + next_random(&seed) % 50;
        for (int i = 0; i < 50; i++) nums[c][i] = 1 + next_random(&seed) % top;
        ks[c] = 1 + next_random(&seed) % 50;
        xs[c] = 1 + next_random(&seed) % ks[c];
    }
    int64_t total = 0, check = 0;
    int64_t sums[50];
    for (int c = 0; c < CASES; c++) {
        int64_t windows = find_x_sum(nums[c], 50, ks[c], xs[c], sums);
        for (int64_t i = 0; i < windows; i++) {
            total += sums[i];
            check = (check * 31 + sums[i]) % 1000000007;
        }
    }
    printf("%d arrays of 50 numbers: sum %lld, checksum %lld\n", CASES, (long long)total, (long long)check);
    free(nums);
    free(ks);
    free(xs);
    return 0;
}

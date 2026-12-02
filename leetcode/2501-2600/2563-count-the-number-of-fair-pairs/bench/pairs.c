// LeetCode #2563 bench, C: the ★ arm (sort, then two binary searches over
// the numbers after each one) over 300 arrays of 2000 numbers, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ARRAYS 300
#define NUMS 2000

static int64_t seed = 2563;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

// the first index in s[lo..n) whose value is not below `key` (strict) or
// above it (inclusive)
static int64_t below(const int64_t *s, int64_t lo, int64_t n, int64_t key, int inclusive) {
    int64_t hi = n;
    while (lo < hi) {
        int64_t mid = lo + (hi - lo) / 2;
        if (inclusive ? s[mid] <= key : s[mid] < key) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static int64_t count_fair_pairs(const int64_t *nums, int64_t n, int64_t lower, int64_t upper) {
    static int64_t s[NUMS];
    memcpy(s, nums, n * sizeof(int64_t));
    qsort(s, n, sizeof(int64_t), cmp);
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++)
        count += below(s, i + 1, n, upper - s[i], 1) - below(s, i + 1, n, lower - s[i], 0);
    return count;
}

int main(void) {
    static int64_t arrays[ARRAYS][NUMS];
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < NUMS; i++) arrays[a][i] = wide_random() % 2000000001 - 1000000000;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int a = 0; a < ARRAYS; a++) arrays[a][next_random() % NUMS] += pass;
        int64_t start = check % ARRAYS;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t a = wide_random() % 2000000001 - 1000000000;
            int64_t b = wide_random() % 2000000001 - 1000000000;
            int64_t v = count_fair_pairs(arrays[(start + i) % ARRAYS], NUMS, a < b ? a : b, a < b ? b : a);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 300 arrays of 2000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

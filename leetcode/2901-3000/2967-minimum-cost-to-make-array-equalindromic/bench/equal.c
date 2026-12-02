// LeetCode #2967: Minimum Cost to Make Array Equalindromic -- C mirror
// of equal.kara (★): the nearest palindromes at or below and at or above
// the median, found by stepping and reversing the digits.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 1000, ROUNDS = 3, N = 1000 };

static int64_t reversed(int64_t x) {
    int64_t back = 0;
    for (int64_t rest = x; rest > 0; rest /= 10) back = back * 10 + rest % 10;
    return back;
}

static int64_t cost(const int64_t *nums, int64_t n, int64_t y) {
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) total += nums[i] > y ? nums[i] - y : y - nums[i];
    return total;
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t minimum_cost(const int64_t *nums, int64_t n) {
    static int64_t sorted[N];
    memcpy(sorted, nums, sizeof(int64_t) * (size_t)n);
    qsort(sorted, (size_t)n, sizeof(int64_t), cmp);
    int64_t median = sorted[n / 2];
    int64_t low = median, high = median;
    while (reversed(low) != low) low--;
    while (reversed(high) != high) high++;
    int64_t a = cost(sorted, n, low), b = cost(sorted, n, high);
    return a < b ? a : b;
}

static int64_t seed = 2967;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            cases[c][i] = 1 + (hi * 32768 + next_random()) % 1000000000;
        }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) check = (check * 31 + minimum_cost(cases[c], N) + round) % 1000000007;
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

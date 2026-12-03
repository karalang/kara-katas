// LeetCode #3289 -- the bench, in C, the same as sneaky.kara: a count for
// every value from 0 to n - 1, taken in one pass; the two values counted
// twice are the answer, in rising order.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void get_sneaky_numbers(const int64_t *nums, size_t len, int64_t *pair) {
    size_t n = len - 2;
    int64_t *count = calloc(n, sizeof(int64_t));
    for (size_t i = 0; i < len; i++) count[nums[i]]++;
    size_t found = 0;
    for (size_t v = 0; v < n; v++)
        if (count[v] == 2) pair[found++] = (int64_t)v;
    free(count);
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void sneaky_of(int64_t n, int64_t *nums) {
    for (int64_t i = 0; i < n; i++) nums[i] = i;
    int64_t a = next_random() % n;
    int64_t b = next_random() % n;
    while (b == a) b = next_random() % n;
    nums[n] = a;
    nums[n + 1] = b;
    for (int64_t i = n + 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t t = nums[i];
        nums[i] = nums[j];
        nums[j] = t;
    }
}

int main(void) {
    // 150000 arrays with n = 100, the constraints' most, all drawn
    // before any is answered
    enum { COUNT = 150000, LEN = 102 };
    seed = 3289;
    int64_t *arrays = malloc((size_t)COUNT * LEN * sizeof(int64_t));
    for (size_t c = 0; c < COUNT; c++) sneaky_of(100, arrays + c * LEN);
    int64_t total = 0, check = 0;
    for (size_t c = 0; c < COUNT; c++) {
        int64_t pair[2];
        get_sneaky_numbers(arrays + c * LEN, LEN, pair);
        total += pair[0] + pair[1];
        check = (check * 31 + pair[0] * 101 + pair[1]) % 1000000007;
    }
    free(arrays);
    printf("150000 arrays of 102 values: value sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

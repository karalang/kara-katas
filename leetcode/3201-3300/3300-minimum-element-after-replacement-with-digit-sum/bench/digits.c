// LeetCode #3300 -- the bench, in C, the same as digits.kara: each value
// replaced by the sum of its digits, taken off the end with % 10 and /
// 10, and the least of those kept.
#include <stdint.h>
#include <stdio.h>

static int64_t digit_sum(int64_t value) {
    int64_t rest = value;
    int64_t sum = 0;
    while (rest > 0) {
        sum += rest % 10;
        rest /= 10;
    }
    return sum;
}

static int64_t min_element(const int64_t *nums, int n) {
    int64_t least = digit_sum(nums[0]);
    for (int i = 1; i < n; i++) {
        int64_t sum = digit_sum(nums[i]);
        if (sum < least) {
            least = sum;
        }
    }
    return least;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[2000][100];

int main(void) {
    // 2000 arrays of 100 values, the constraints' most, from 1 to 10000,
    // all drawn before any is answered, then answered 60 times over
    seed = 3300;
    for (int c = 0; c < 2000; c++) {
        for (int i = 0; i < 100; i++) {
            cases[c][i] = 1 + next_random() % 10000;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 60; round++) {
        for (int c = 0; c < 2000; c++) {
            int64_t least = min_element(cases[c], 100);
            total += least;
            check = (check * 31 + least) % 1000000007;
        }
    }
    printf("2000 arrays of 100 values, 60 rounds: least sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

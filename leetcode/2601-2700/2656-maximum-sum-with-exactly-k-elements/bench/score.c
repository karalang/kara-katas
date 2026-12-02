// LeetCode #2656: Maximum Sum With Exactly K Elements -- the ★ arm in C,
// benched: the largest number found by one scan, the score in closed
// form, and the same workload as score.kara.

#include <stdint.h>
#include <stdio.h>

#define N 200000

static int64_t seed = 2656;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t big(void) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % 1000000000 + 1;
}

static int64_t maximize_sum(const int64_t *nums, int64_t n, int64_t k) {
    int64_t m = nums[0];
    for (int64_t i = 0; i < n; i++)
        if (nums[i] > m) m = nums[i];
    return k * m + k * (k - 1) / 2;
}

int main(void) {
    static int64_t nums[N];
    for (int i = 0; i < N; i++) nums[i] = big();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 2000; pass++) {
        for (int j = 0; j < 100; j++) {
            int64_t a = next_random();
            int64_t b = next_random();
            nums[(a * 32768 + b) % N] = big();
        }
        int64_t k = next_random() % 1000 + 1;
        int64_t answer = maximize_sum(nums, N, k);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("2000 passes over 200000 numbers: checksum %lld\n", (long long)check);
    return 0;
}

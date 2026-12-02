// LeetCode #2601: Prime Subtraction Operation -- the ★ arm in C, benched:
// the same sieve and greedy and the same workload as prime.kara.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool prime_sub_operation(const int64_t *nums, int n) {
    bool prime[1001];
    for (int i = 0; i <= 1000; i++) prime[i] = true;
    prime[0] = prime[1] = false;
    for (int i = 2; i <= 1000; i++)
        if (prime[i])
            for (int j = i * i; j <= 1000; j += i) prime[j] = false;
    int64_t largest_below[1002];
    largest_below[0] = 0;
    for (int m = 1; m <= 1001; m++) largest_below[m] = prime[m - 1] ? m - 1 : largest_below[m - 1];
    int64_t prev = 0;
    for (int i = 0; i < n; i++) {
        if (nums[i] <= prev) return false;
        prev = nums[i] - largest_below[nums[i] - prev];
    }
    return true;
}

static int64_t seed = 2601;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t clamp(int64_t v) { return v < 1 ? 1 : v > 1000 ? 1000 : v; }

int main(void) {
    int64_t nums[150];
    int64_t x = 0;
    for (int i = 0; i < 150; i++) {
        x = clamp(x + next_random() % 14 - 3);
        nums[i] = x;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200000; pass++) {
        int64_t i = next_random() % 150;
        nums[i] = clamp(nums[i] + next_random() % 7 - 3);
        int64_t answer = prime_sub_operation(nums, 150) ? 1 : 0;
        check = (check * 31 + answer + pass) % 1000000007;
    }
    printf("200000 passes over 150 numbers: checksum %lld\n", (long long)check);
    return 0;
}

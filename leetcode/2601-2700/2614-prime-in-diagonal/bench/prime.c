// LeetCode #2614: Prime In Diagonal -- the ★ arm in C, benched: trial
// division up to the square root for each diagonal number (the grid one
// array of n * n), and the same workload as prime.kara.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static bool is_prime(int64_t x) {
    if (x < 2) return false;
    for (int64_t d = 2; d * d <= x; d++)
        if (x % d == 0) return false;
    return true;
}

static int64_t diagonal_prime(const int64_t *nums, int64_t n) {
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t pair[2] = {nums[i * n + i], nums[i * n + n - 1 - i]};
        for (int k = 0; k < 2; k++)
            if (pair[k] > best && is_prime(pair[k])) best = pair[k];
    }
    return best;
}

static int64_t seed = 2614;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    const int64_t n = 300;
    int64_t *nums = malloc(n * n * sizeof(int64_t));
    for (int64_t i = 0; i < n * n; i++) nums[i] = wide() % 4000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 5000; pass++) {
        for (int r = 0; r < 10; r++) {
            int64_t i = next_random() % n;
            int64_t j = next_random() % 2 == 0 ? i : n - 1 - i;
            nums[i * n + j] = wide() % 4000000 + 1;
        }
        check = (check * 31 + diagonal_prime(nums, n) + pass) % 1000000007;
    }
    printf("5000 passes over a 300 by 300 grid: checksum %lld\n", (long long)check);
    free(nums);
    return 0;
}

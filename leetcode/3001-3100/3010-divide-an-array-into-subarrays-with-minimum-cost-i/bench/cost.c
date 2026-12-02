// LeetCode #3010: Divide an Array Into Subarrays With Minimum Cost I --
// the bench twin of cost.kara: nums[0] and the two smallest values after
// it, kept in one pass as the smallest and the runner-up.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3010;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t minimum_cost(const int64_t *nums, int64_t n) {
    int64_t smallest = INT64_MAX, runner_up = INT64_MAX;
    for (int64_t i = 1; i < n; i++) {
        int64_t x = nums[i];
        if (x < smallest) {
            runner_up = smallest;
            smallest = x;
        } else if (x < runner_up) {
            runner_up = x;
        }
    }
    return nums[0] + smallest + runner_up;
}

int main(void) {
    const int64_t count = 200000, rounds = 10;
    int64_t *cases = malloc(sizeof *cases * count * 50);
    for (int64_t i = 0; i < count * 50; i++) {
        cases[i] = 1 + next_random() % 50;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + minimum_cost(cases + c * 50, 50) + round) % 1000000007;
        }
    }
    printf("%lld arrays of 50 values, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

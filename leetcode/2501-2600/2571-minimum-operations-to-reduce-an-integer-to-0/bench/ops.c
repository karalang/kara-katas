/* LeetCode #2571: Minimum Operations to Reduce an Integer to 0 -- the ★
 * arm's greedy from the lowest bit, benched; mirrors ops.kara. */
#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007LL
#define COUNT 300000

static int64_t seed = 2571;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}
static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t min_operations(int64_t n) {
    int64_t ops = 0;
    while (n > 0) {
        if ((n & 1) == 0) {
            n >>= 1;
        } else if ((n & 3) == 3) {
            n += 1;
            ops += 1;
        } else {
            n -= 1;
            ops += 1;
        }
    }
    return ops;
}

int main(void) {
    static int64_t nums[COUNT];
    for (int i = 0; i < COUNT; i++) nums[i] = wide() % 100000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int j = 0; j < 1000; j++) {
            int64_t at = wide() % COUNT;
            nums[at] = wide() % 100000 + 1;
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++)
            check = (check * 31 + min_operations(nums[(start + i) % COUNT]) + pass) % MOD;
    }
    printf("20 passes over 300000 numbers to 10^5: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #3012: Minimize Length of Array Using Operations -- the bench
// twin of shrink.kara: 1 when some value is not a multiple of the
// smallest, else the smallest's copies paired off.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3012;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t minimum_array_length(const int64_t *nums, int64_t n) {
    int64_t m = nums[0];
    for (int64_t i = 1; i < n; i++) {
        if (nums[i] < m) {
            m = nums[i];
        }
    }
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] % m != 0) {
            return 1;
        }
    }
    int64_t copies = 0;
    for (int64_t i = 0; i < n; i++) {
        copies += nums[i] == m;
    }
    return (copies + 1) / 2;
}

int main(void) {
    const int64_t count = 100, n = 100000, rounds = 5;
    int64_t *cases = malloc(sizeof *cases * count * n);
    for (int64_t c = 0; c < count; c++) {
        int64_t *nums = cases + c * n;
        int64_t base = 1 + next_random() % 1000;
        for (int64_t i = 0; i < n; i++) {
            nums[i] = base * (1 + next_random() % 1000);
        }
        if (c % 2 == 1) {
            nums[next_random() % n] = base * 1000 + 1;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + minimum_array_length(cases + c * n, n) + round) % 1000000007;
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

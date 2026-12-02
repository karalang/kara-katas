// LeetCode #3022: Minimize OR of Remaining Elements Using Operations --
// the bench twin of least.kara: bit by bit from the top, a bit kept out
// of the answer when the runs that clear every bit kept out need at
// most k merges.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t min_or_after_operations(const int64_t *nums, int64_t n, int64_t k) {
    int64_t answer = 0, out = 0;
    for (int bit = 29; bit >= 0; bit--) {
        int64_t trial = out | (int64_t)1 << bit;
        int64_t merges = 0, run = -1;
        for (int64_t i = 0; i < n; i++) {
            run = run & nums[i] & trial;
            if (run != 0)
                merges++;
            else
                run = -1;
        }
        if (merges > k)
            answer |= (int64_t)1 << bit;
        else
            out = trial;
    }
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 20, n = 100000, rounds = 5;
    int64_t seed = 3022;
    int64_t *nums = malloc(count * n * sizeof(int64_t)), ks[20];
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++) {
            int64_t hi = next_random(&seed);
            int64_t lo = next_random(&seed);
            nums[c * n + i] = (hi << 15 | lo) % (1 << 30);
        }
        ks[c] = next_random(&seed) % n;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + min_or_after_operations(nums + c * n, n, ks[c]) + round) % 1000000007;
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(nums);
    return 0;
}

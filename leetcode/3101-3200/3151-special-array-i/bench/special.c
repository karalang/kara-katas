// LeetCode #3151 -- the ★ arm in C: each value against the one before
// it, returning false at the first pair of the same parity.
#include <stdint.h>
#include <stdio.h>

static int is_array_special(const int64_t *nums, int n) {
    for (int i = 1; i < n; i++)
        if (nums[i] % 2 == nums[i - 1] % 2) return 0;
    return 1;
}

static int64_t seed = 3151;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t arrays[10000][100];
    for (int a = 0; a < 10000; a++) {
        int64_t start = next_random() % 2;
        for (int i = 0; i < 100; i++) arrays[a][i] = 2 * (next_random() % 50) + 1 - (start + i) % 2;
        if (next_random() % 4 == 0) arrays[a][99] = arrays[a][98];
    }
    int64_t special = 0, check = 0;
    for (int r = 0; r < 90; r++)
        for (int a = 0; a < 10000; a++)
            if (is_array_special(arrays[a], 100)) {
                special++;
                check = (check * 31 + a) % 1000000007;
            }
    printf("10000 arrays of 100 values, 90 rounds: %lld special, checksum %lld\n", (long long)special, (long long)check);
    return 0;
}

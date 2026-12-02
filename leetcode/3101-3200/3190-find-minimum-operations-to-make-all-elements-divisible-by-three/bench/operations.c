// Mirror of operations.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 3190;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t minimum_operations(const int64_t *nums, int64_t n) {
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++) count += nums[i] % 3 != 0;
    return count;
}

int main(void) {
    static int64_t arrays[2000][50];
    for (int a = 0; a < 2000; a++)
        for (int i = 0; i < 50; i++) arrays[a][i] = 1 + next_random() % 50;
    int64_t total = 0, check = 0;
    for (int round = 0; round < 1000; round++) {
        for (int a = 0; a < 2000; a++) {
            int64_t operations = minimum_operations(arrays[a], 50);
            total += operations;
            check = (check * 31 + operations) % 1000000007;
        }
    }
    printf("2000 arrays of 50 values, 1000 rounds: operations sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

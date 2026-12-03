// Mirror of operations.kara (the ★ arm) and its bench. Each answer is
// given its own copy of the array, as the Kāra arm takes it `own`.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000

static int64_t seed = 3192;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t min_operations(int64_t *nums, int64_t n) {
    int64_t operations = 0;
    for (int64_t i = 0; i < n; i++)
        if ((nums[i] ^ (operations % 2)) == 0) operations++;
    free(nums);
    return operations;
}

int main(void) {
    static int64_t arrays[8][N];
    for (int64_t t = 0; t < 8; t++) {
        int64_t bit = next_random() % 2;
        for (int64_t i = 0; i < N; i++) {
            if (next_random() % (t + 2) == 0) bit = 1 - bit;
            arrays[t][i] = bit;
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 130; round++) {
        for (int t = 0; t < 8; t++) {
            int64_t *copy = malloc(N * sizeof(int64_t));
            memcpy(copy, arrays[t], N * sizeof(int64_t));
            int64_t operations = min_operations(copy, N);
            total += operations;
            check = (check * 31 + operations) % 1000000007;
        }
    }
    printf("8 arrays of 100000 bits, 130 rounds: operations sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

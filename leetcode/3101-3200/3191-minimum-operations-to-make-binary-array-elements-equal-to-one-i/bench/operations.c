// Mirror of operations.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000

static int64_t seed = 3191;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t min_operations(const int64_t *given, int64_t n) {
    int64_t *nums = malloc(n * sizeof(int64_t));
    memcpy(nums, given, n * sizeof(int64_t));
    int64_t operations = 0;
    for (int64_t i = 0; i < n - 2; i++) {
        if (nums[i] == 0) {
            for (int64_t k = i; k < i + 3; k++) nums[k] ^= 1;
            operations++;
        }
    }
    int64_t answer = nums[n - 2] == 1 && nums[n - 1] == 1 ? operations : -1;
    free(nums);
    return answer;
}

int main(void) {
    static int64_t arrays[8][N];
    for (int t = 0; t < 8; t++) {
        for (int64_t i = 0; i < N; i++) arrays[t][i] = 1;
        for (int64_t f = 0; f < 10000 * (t + 1); f++) {
            int64_t r = next_random() * 32768;
            int64_t at = (r + next_random()) % 99998;
            for (int64_t k = at; k < at + 3; k++) arrays[t][k] = 1 - arrays[t][k];
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 80; round++) {
        for (int t = 0; t < 8; t++) {
            int64_t operations = min_operations(arrays[t], N);
            total += operations;
            check = (check * 31 + operations + 1) % 1000000007;
        }
    }
    printf("8 arrays of 100000 bits, 80 rounds: operations sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

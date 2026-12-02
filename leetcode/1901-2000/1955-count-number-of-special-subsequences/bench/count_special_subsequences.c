// LeetCode #1955 bench: ten lists of 10^5 values built once, five of
// random 0s, 1s and 2s and five of runs of 1 to 20 of each in turn, then 500
// calls of the ★ arm, each on the list the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MOD 1000000007LL
#define N 100000

static int64_t count_special_subsequences(const int64_t *nums, int n) {
    // `zeros` counts the subsequences of zeros alone, `ones` those of zeros
    // then ones, `twos` the special ones
    int64_t zeros = 0, ones = 0, twos = 0;
    for (int i = 0; i < n; i++) {
        int64_t x = nums[i];
        if (x == 0) {
            zeros = (2 * zeros + 1) % MOD;
        } else if (x == 1) {
            ones = (2 * ones + zeros) % MOD;
        } else {
            twos = (2 * twos + ones) % MOD;
        }
    }
    return twos;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1955;
    int64_t *lists[10];
    for (int k = 0; k < 10; k++) {
        int64_t *nums = malloc(N * sizeof(int64_t));
        int len = 0;
        int64_t stage = 0;
        while (len < N) {
            if (k % 2 == 0) {
                nums[len++] = next_random(&seed) % 3;
            } else {
                int64_t run = 1 + next_random(&seed) % 20;
                for (int64_t r = 0; r < run; r++) {
                    if (len < N) nums[len++] = stage;
                }
                stage = (stage + 1) % 3;
            }
        }
        lists[k] = nums;
    }
    int64_t check = 0;
    for (int c = 0; c < 500; c++) {
        check = (check * 31 + count_special_subsequences(lists[check % 10], N)) % 1000000007;
    }
    printf("500 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 10; k++) free(lists[k]);
    return 0;
}

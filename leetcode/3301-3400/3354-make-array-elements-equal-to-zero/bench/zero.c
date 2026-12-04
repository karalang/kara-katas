// LeetCode #3354 -- the bench in C, the ★ arm: one pass with the sum to
// the left of each place and the total; a 0 gives 2 when its sides are
// equal and 1 when they differ by one.
#include <stdint.h>
#include <stdio.h>

#define ARRAYS 1000
#define N 100
#define ROUNDS 900

static int64_t count_valid_selections(const int64_t *nums, int64_t n) {
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        total += nums[i];
    }
    int64_t left = 0;
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] == 0) {
            int64_t d = left - (total - left);
            if (d == 0) {
                count += 2;
            } else if (d == 1 || d == -1) {
                count += 1;
            }
        }
        left += nums[i];
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 1000 arrays of 100 values, the constraints' most, from 0 to 2, drawn
    // once; then 900 rounds, each setting one place in every array to a
    // new value and answering every array again
    int64_t seed = 3354;
    static int64_t arrays[ARRAYS][N];
    for (int j = 0; j < ARRAYS; j++) {
        for (int i = 0; i < N; i++) {
            arrays[j][i] = next_random(&seed) % 3;
        }
    }
    int64_t total = 0;
    int64_t check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        for (int64_t j = 0; j < ARRAYS; j++) {
            arrays[j][(r * 37 + j) % N] = (r + j) % 3;
            int64_t got = count_valid_selections(arrays[j], N);
            total += got;
            check = (check * 31 + got) % 1000000007;
        }
    }
    printf("%d rounds over %d arrays of %d values: sum %lld, checksum %lld\n", ROUNDS, ARRAYS, N, (long long)total, (long long)check);
    return 0;
}

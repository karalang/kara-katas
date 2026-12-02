// LeetCode #2905: Find Indices With Index and Value Difference II -- the
// bench's C mirror (see extremes.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2905;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void find_indices(const int64_t *nums, int64_t n, int64_t d, int64_t v, int64_t pair[2]) {
    int64_t low = 0, high = 0;
    for (int64_t j = d; j < n; j++) {
        int64_t i = j - d;
        if (nums[i] < nums[low]) low = i;
        if (nums[i] > nums[high]) high = i;
        if (nums[j] - nums[low] >= v) {
            pair[0] = low;
            pair[1] = j;
            return;
        }
        if (nums[high] - nums[j] >= v) {
            pair[0] = high;
            pair[1] = j;
            return;
        }
    }
    pair[0] = pair[1] = -1;
}

int main(void) {
    enum { COUNT = 200, ROUNDS = 5, N = 100000 };
    int64_t *nums = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *ds = malloc(sizeof(int64_t) * COUNT), *vs = malloc(sizeof(int64_t) * COUNT);
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            nums[(int64_t)c * N + i] = (a * 32768 + next_random()) % 1000000000;
        }
        ds[c] = next_random() % N;
        vs[c] = 999980000 + next_random() % 20001;
    }
    int64_t found = 0, check = 0, pair[2];
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            find_indices(nums + (int64_t)c * N, N, ds[c], vs[c], pair);
            if (pair[0] >= 0) found++;
            check = (check * 31 + (pair[0] + 1) * 100003 + pair[1] + 1 + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: %lld pairs found, checksum %lld\n", COUNT, N, ROUNDS, (long long)found, (long long)check);
    free(nums);
    free(ds);
    free(vs);
    return 0;
}

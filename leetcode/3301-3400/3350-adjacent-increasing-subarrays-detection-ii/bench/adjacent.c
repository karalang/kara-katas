// LeetCode #3350 -- the bench in C, the ★ arm: the run so far and the run
// before it, each run offering `run / 2` and `min(previous, run)`.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ARRAYS 48
#define N 200000

static int64_t max_increasing_subarrays(const int64_t *nums, int64_t n) {
    int64_t best = 0, previous = 0, current = 1;
    for (int64_t i = 1; i < n; i++) {
        if (nums[i] > nums[i - 1]) {
            current++;
        } else {
            previous = current;
            current = 1;
        }
        int64_t half = current / 2;
        int64_t across = previous < current ? previous : current;
        int64_t offer = half > across ? half : across;
        if (offer > best) best = offer;
    }
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 48 arrays of 200000 values, the constraints' most, all drawn before
    // any is answered: each a walk that falls 1 time in 2 to 2^13
    int64_t seed = 3350;
    int64_t *arrays = malloc(sizeof(int64_t) * ARRAYS * N);
    for (int a = 0; a < ARRAYS; a++) {
        int64_t *nums = arrays + (int64_t)a * N;
        int64_t fall = (int64_t)1 << (1 + a % 13);
        nums[0] = next_random(&seed) % 1000;
        for (int i = 1; i < N; i++) {
            int64_t r = next_random(&seed);
            int64_t step = r % fall == 0 ? -(r % 50) : 1 + r % 50;
            nums[i] = nums[i - 1] + step;
        }
    }
    int64_t total = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        int64_t k = max_increasing_subarrays(arrays + (int64_t)a * N, N);
        total += k;
        check = (check * 31 + k) % 1000000007;
    }
    printf("%d arrays of 200000 values: sum %lld, checksum %lld\n", ARRAYS, (long long)total, (long long)check);
    free(arrays);
    return 0;
}

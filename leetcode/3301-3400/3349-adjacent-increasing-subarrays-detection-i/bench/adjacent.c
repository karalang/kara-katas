// LeetCode #3349 -- the bench in C, the ★ arm: run lengths `up[i]` of
// the strictly increasing run ending at `i`, and two adjacent subarrays
// of length `k`, the first ending at `i`, when `up[i]` and `up[i + k]`
// reach `k`.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ARRAYS 14000
#define N 100

static bool has_increasing_subarrays(const int64_t *nums, int64_t n, int64_t k) {
    int64_t *up = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) up[i] = 1;
    for (int64_t i = 1; i < n; i++)
        if (nums[i] > nums[i - 1]) up[i] = up[i - 1] + 1;
    bool found = false;
    for (int64_t i = k - 1; i < n - k; i++) {
        if (up[i] >= k && up[i + k] >= k) {
            found = true;
            break;
        }
    }
    free(up);
    return found;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 14000 arrays of 100 values, the constraints' most, all drawn before
    // any is answered, rising in steps 1 time in 1 to 6; each asked for
    // every k from 1 to 50
    int64_t seed = 3349;
    int64_t *arrays = malloc(sizeof(int64_t) * ARRAYS * N);
    for (int a = 0; a < ARRAYS; a++) {
        int64_t *nums = arrays + (int64_t)a * N;
        int64_t rise = 1 + next_random(&seed) % 6;
        nums[0] = next_random(&seed) % 21 - 10;
        for (int i = 1; i < N; i++) {
            int64_t step;
            if (next_random(&seed) % rise == 0) step = -(next_random(&seed) % 10);
            else step = 1 + next_random(&seed) % 10;
            nums[i] = nums[i - 1] + step;
        }
    }
    int64_t yes = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        for (int64_t k = 1; k <= 50; k++) {
            bool found = has_increasing_subarrays(arrays + (int64_t)a * N, N, k);
            if (found) yes++;
            check = (check * 3 + (found ? 2 : 1)) % 1000000007;
        }
    }
    printf("%d arrays of 100 values, every k: %lld true, checksum %lld\n", ARRAYS, (long long)yes, (long long)check);
    free(arrays);
    return 0;
}

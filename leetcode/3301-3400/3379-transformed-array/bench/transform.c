// LeetCode #3379 -- the bench in C, the ★ arm: each place reads the value
// as many places away as its own value says, the array wrapping around;
// that place is i plus the value taken modulo n into 0..n, C's `%` made
// non-negative. The result malloced and freed each round, as a vector is.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *construct_transformed_array(const int64_t *nums, int64_t n) {
    int64_t *result = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) {
        int64_t j = (i + nums[i]) % n;
        if (j < 0) j += n;
        result[i] = nums[j];
    }
    return result;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 100 values from -100 to 100, the constraints' most, drawn once; then
    // 800000 rounds, the r-th drawing one value anew and transforming the
    // array again, its values summed
    int64_t seed = 3379;
    int64_t nums[100];
    for (int i = 0; i < 100; i++) nums[i] = next_random(&seed) % 201 - 100;
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 800000; r++) {
        nums[r % 100] = next_random(&seed) % 201 - 100;
        int64_t *result = construct_transformed_array(nums, 100);
        int64_t got = 0;
        for (int i = 0; i < 100; i++) got += result[i];
        free(result);
        total += got;
        check = (check * 31 + got + 10001) % 1000000007;
    }
    printf("800000 rounds over 100 values: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

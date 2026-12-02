// LeetCode #3069 -- the bench twin of split.kara in C: the two arrays
// malloc'd for each call, the second copied after the first.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t *result_array(const int64_t *nums, int64_t n) {
    int64_t *arr1 = malloc(sizeof *arr1 * n);
    int64_t *arr2 = malloc(sizeof *arr2 * n);
    int64_t len1 = 0, len2 = 0;
    arr1[len1++] = nums[0];
    arr2[len2++] = nums[1];
    for (int64_t i = 2; i < n; i++) {
        if (arr1[len1 - 1] > arr2[len2 - 1]) {
            arr1[len1++] = nums[i];
        } else {
            arr2[len2++] = nums[i];
        }
    }
    memcpy(arr1 + len1, arr2, sizeof *arr2 * len2);
    free(arr2);
    return arr1;
}

static int64_t seed = 3069;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 20000, size = 50, rounds = 40;
    int64_t *cases = malloc(sizeof *cases * count * size);
    int64_t pool[100];
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < 100; i++) {
            pool[i] = i + 1;
        }
        for (int64_t i = 99; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t t = pool[i];
            pool[i] = pool[j];
            pool[j] = t;
        }
        memcpy(cases + c * size, pool, sizeof *pool * size);
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t *result = result_array(cases + c * size, size);
            check = (check * 31 + result[round] * 100 + result[size - 1 - round]) % 1000000007;
            free(result);
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

// LeetCode #2966: Divide Array Into Arrays With Max Difference -- C
// mirror of divide.kara (★): sorted, then cut into threes in order,
// failing if some three neighbours spread more than k. The arrays are
// written into one caller's buffer of n numbers; the answer is their
// count, 0 when the numbers do not divide.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 2000, ROUNDS = 5, N = 999 };

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t divide_array(const int64_t *nums, int64_t n, int64_t k, int64_t *arrays) {
    memcpy(arrays, nums, sizeof(int64_t) * (size_t)n);
    qsort(arrays, (size_t)n, sizeof(int64_t), cmp);
    for (int64_t i = 0; i < n; i += 3)
        if (arrays[i + 2] - arrays[i] > k) return 0;
    return n / 3;
}

static int64_t fold(const int64_t *arrays, int64_t count) {
    int64_t check = count;
    for (int64_t i = 0; i < 3 * count; i++) check = (check * 31 + arrays[i]) % 1000000007;
    return check;
}

static int64_t seed = 2966;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t nums[COUNT][N];
static int64_t ks[COUNT];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = 1 + next_random() % 300;
        ks[c] = next_random() % 6;
    }
    int64_t arrays[N];
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t count = divide_array(nums[c], N, ks[c], arrays);
            check = (check * 31 + fold(arrays, count) + round) % 1000000007;
        }
    printf("%d arrays of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

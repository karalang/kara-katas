// LeetCode #2562 bench, C: the ★ arm (two pointers, each pair joined by
// shifting the first left by the last one's digits) over 2000 arrays of
// 999 numbers, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define ARRAYS 2000
#define NUMS 999

static int64_t seed = 2562;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t shift(int64_t x) {
    int64_t p = 10;
    while (p <= x) p *= 10;
    return p;
}

static int64_t conc_val(const int64_t *nums, int64_t n) {
    int64_t value = 0, i = 0, j = n - 1;
    while (i < j) {
        value += nums[i] * shift(nums[j]) + nums[j];
        i++;
        j--;
    }
    if (i == j) value += nums[i];
    return value;
}

int main(void) {
    static int64_t arrays[ARRAYS][NUMS];
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < NUMS; i++) arrays[a][i] = next_random() % 10000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int a = 0; a < ARRAYS; a++) arrays[a][next_random() % NUMS] += pass;
        int64_t start = check % ARRAYS;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t v = conc_val(arrays[(start + i) % ARRAYS], NUMS);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 2000 arrays of 999 numbers: checksum %lld\n", (long long)check);
    return 0;
}

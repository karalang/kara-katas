// LeetCode #2553: Separate the Digits in an Array -- the ★ arm in C,
// benched: each number's digits come off the right with % 10 and / 10,
// gathered in reverse and appended back to front, the same workload as
// digits.kara. The answer is a new buffer, as the Kāra arm's is a new
// vector.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *separate_digits(const int64_t *nums, int64_t n, int64_t *len) {
    int64_t cap = 16, used = 0;
    int64_t *out = malloc(cap * sizeof *out);
    int64_t part[24];
    for (int64_t i = 0; i < n; i++) {
        int64_t k = 0, m = nums[i];
        while (m > 0) {
            part[k++] = m % 10;
            m /= 10;
        }
        while (k > 0) {
            if (used == cap) {
                cap *= 2;
                out = realloc(out, cap * sizeof *out);
            }
            out[used++] = part[--k];
        }
    }
    *len = used;
    return out;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 100000, seed = 2553;
    int64_t *nums = malloc(n * sizeof *nums);
    for (int64_t i = 0; i < n; i++) nums[i] = place(&seed, 100000) + 1;
    int64_t check = 0;
    for (int64_t p = 0; p < 300; p++) {
        for (int k = 0; k < 1000; k++) {
            int64_t at = place(&seed, n);
            nums[at] = place(&seed, 100000) + 1;
        }
        int64_t len;
        int64_t *answer = separate_digits(nums, n, &len);
        for (int k = 0; k < 100; k++) check = (check * 11 + answer[place(&seed, len)]) % 1000000007;
        check = (check + len + p) % 1000000007;
        free(answer);
    }
    printf("300 passes over %lld numbers: checksum %lld\n", (long long)n, (long long)check);
    free(nums);
    return 0;
}

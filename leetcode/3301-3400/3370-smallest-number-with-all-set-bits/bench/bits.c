// LeetCode #3370 -- the bench in C, the ★ arm: the numbers whose binary is
// all 1s, each twice the last and one more, walked up to the first no
// less than n.
#include <stdint.h>
#include <stdio.h>

static int64_t smallest_number(int64_t n) {
    int64_t x = 1;
    while (x < n) x = 2 * x + 1;
    return x;
}

// ---- the bench ---------------------------------------------------------

int main(void) {
    // 9 * 10^6 values of n from 1 to 1000, the constraints' range, the
    // i-th 1 + (7919 i + the running sum % 10) % 1000, so no answer can
    // be worked out ahead of the one before
    int64_t total = 0, check = 0;
    for (int64_t i = 0; i < 9000000; i++) {
        int64_t got = smallest_number(1 + (7919 * i + total % 10) % 1000);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("9000000 n: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

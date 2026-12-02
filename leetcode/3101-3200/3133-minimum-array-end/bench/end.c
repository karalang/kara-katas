// LeetCode #3133 -- the ★ arm in C: x with n - 1 written into its zero
// bits, lowest first.
#include <stdint.h>
#include <stdio.h>

static int64_t min_end(int64_t n, int64_t x) {
    int64_t result = x, rest = n - 1, bit = 0;
    while (rest > 0) {
        if (((x >> bit) & 1) == 0) {
            result |= (rest & 1) << bit;
            rest >>= 1;
        }
        bit++;
    }
    return result;
}

int main(void) {
    const int64_t count = 1200000;
    int64_t check = 0;
    for (int64_t i = 0; i < count; i++) {
        int64_t n = 1 + i * 2654435761LL % 100000000;
        int64_t x = 1 + (i * 40503 + 12345) % 100000000;
        check = (check * 31 + min_end(n, x) % 1000000007) % 1000000007;
    }
    printf("%lld pairs up to 10^8: checksum %lld\n", (long long)count, (long long)check);
    return 0;
}

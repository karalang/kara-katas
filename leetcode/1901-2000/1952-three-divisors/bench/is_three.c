// LeetCode #1952 bench: 3000000 calls of the ★ arm, each on the `n` from 1
// to 10^4 the checksum so far picks, half of them squares.
#include <stdint.h>
#include <stdio.h>

// exactly three divisors, 1, p and p^2, is the square of a prime
static int is_three(int64_t n) {
    int64_t r = 1;
    while ((r + 1) * (r + 1) <= n) r++;
    if (r * r != n || r < 2) return 0;
    for (int64_t d = 2; d * d <= r; d++)
        if (r % d == 0) return 0;
    return 1;
}

int main(void) {
    int64_t check = 0;
    for (int c = 0; c < 3000000; c++) {
        int64_t r = 1 + check % 100;
        int64_t n = check % 2 == 0 ? r * r : 1 + check % 10000;
        check = (check * 31 + (is_three(n) ? 7 : 3)) % 1000000007;
    }
    printf("3000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

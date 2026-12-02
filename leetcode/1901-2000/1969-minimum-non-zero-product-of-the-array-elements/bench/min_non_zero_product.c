// LeetCode #1969 bench: 10^6 calls of the ★ arm, each on the `p` from 1 to
// 60 the checksum so far picks.

#include <stdio.h>

#define MOD 1000000007LL

// `base` to the power `e`, modulo `MOD`, by squaring
static long long power(long long base, long long e) {
    long long result = 1;
    long long b = base % MOD;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % MOD;
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static long long min_non_zero_product(long long p) {
    // the largest value times `2^p - 2` to the power of the number of
    // pairs, `2^(p - 1) - 1`
    long long top = (1LL << p) - 1;
    return top % MOD * power(top - 1, (1LL << (p - 1)) - 1) % MOD;
}

int main(void) {
    long long check = 0;
    for (int r = 0; r < 1000000; r++) {
        check = (check * 31 + min_non_zero_product(check % 60 + 1)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", check);
    return 0;
}

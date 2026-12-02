// LeetCode #1922: Count Good Numbers -- bench: the ★ arm, 1000000 calls,
// each number of places up to 10^15 drawn from the checksum so far
#include <stdio.h>
#include <stdint.h>

#define MOD 1000000007LL

static int64_t power(int64_t base, int64_t exp) {
    int64_t result = 1, b = base % MOD, e = exp;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % MOD;
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static int64_t count_good_numbers(int64_t n) {
    return power(5, (n + 1) / 2) * power(4, n / 2) % MOD;
}

int main(void) {
    int64_t check = 0;
    for (int64_t i = 0; i < 1000000; i++) {
        int64_t n = 1 + (check * 1000003 + i * 7919) % 1000000000000000LL;
        check = (check * 31 + count_good_numbers(n)) % MOD;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #2930: Number of Strings Which Can Be Rearranged to Contain
// Substring -- the bench's C mirror (see count.kara).
#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007LL

static int64_t power(int64_t base, int64_t exp) {
    int64_t result = 1, b = base % MOD, e = exp;
    while (e > 0) {
        if (e & 1) result = result * b % MOD;
        b = b * b % MOD;
        e >>= 1;
    }
    return result;
}

// strings of `e` and `others` other letters with at most one `e`
static int64_t few_e(int64_t others, int64_t n) {
    return (power(others, n) + n % MOD * power(others, n - 1)) % MOD;
}

static int64_t string_count(int64_t n) {
    int64_t shrt = 2 * power(25, n) + few_e(25, n) - power(24, n) - 2 * few_e(24, n) + few_e(23, n);
    return ((power(26, n) - shrt) % MOD + 2 * MOD) % MOD;
}

int main(void) {
    enum { ROUNDS = 6 };
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int64_t n = 1; n <= 100000; n++)
            check = (check * 31 + string_count(n) + round) % 1000000007;
    printf("100000 lengths, %d rounds: checksum %lld\n", ROUNDS, (long long)check);
    return 0;
}

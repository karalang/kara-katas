// LeetCode #1999 bench -- C: the star arm (breadth-first
// search over the candidate values, seeded with the distinct
// nonzero digits in ascending order, children appended in
// ascending digit order within the 2147483647 cap) on 20000
// random cases from the LCG: k in 1..1000, both digits in 0..9.
// The checksum folds in got + 1, so a -1 answer contributes 0.
#include <stdio.h>

static long long smallest_greater_multiple_two_digits(long long k, long long digit1, long long digit2) {
    long long lo = digit1 < digit2 ? digit1 : digit2;
    long long hi = digit1 < digit2 ? digit2 : digit1;
    long long digits[2] = {lo, hi};
    long long ndigits = hi != lo ? 2 : 1;
    /* at most 2046 candidate values are ever queued */
    long long queue[4096];
    long long head = 0, tail = 0;
    for (long long i = 0; i < ndigits; i++) {
        if (digits[i] != 0) queue[tail++] = digits[i];
    }
    while (head < tail) {
        long long v = queue[head++];
        if (v > k && v % k == 0) return v;
        for (long long i = 0; i < ndigits; i++) {
            long long next = v * 10 + digits[i];
            if (next <= 2147483647LL) queue[tail++] = next;
        }
    }
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 1999;
    long long check = 0;
    for (int i = 0; i < 20000; i++) {
        long long k = 1 + next_random(&seed) % 1000;
        long long d1 = next_random(&seed) % 10;
        long long d2 = next_random(&seed) % 10;
        long long got = smallest_greater_multiple_two_digits(k, d1, d2);
        check = (check * 131 + got + 1) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}

// LeetCode #2652: Sum Multiples -- the ★ arm in C, benched: every number
// from 1 to n, added when 3, 5 or 7 divides it, and the same workload as
// multiples.kara.

#include <stdint.h>
#include <stdio.h>

static int64_t seed = 2652;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t sum_of_multiples(int64_t n) {
    int64_t total = 0;
    for (int64_t k = 1; k <= n; k++)
        if (k % 3 == 0 || k % 5 == 0 || k % 7 == 0) total += k;
    return total;
}

int main(void) {
    int64_t check = 0;
    for (int64_t q = 0; q < 600; q++) {
        int64_t hi = next_random();
        int64_t n = (hi * 32768 + next_random()) % 1000000 + 1;
        check = (check * 1009 + sum_of_multiples(n) + q) % 1000000007;
    }
    printf("600 questions of n up to 1000000: checksum %lld\n", (long long)check);
    return 0;
}

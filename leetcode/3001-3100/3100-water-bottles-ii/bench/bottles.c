// LeetCode #3100 bench -- the ★ arm's mirror: only the empties matter;
// while they reach the rate, trade for a full bottle, drink it and raise
// the rate.
#include <stdio.h>

static long long max_bottles_drunk(long long num_bottles, long long num_exchange) {
    long long drunk = num_bottles;
    long long empty = num_bottles;
    long long rate = num_exchange;
    while (empty >= rate) {
        empty -= rate;
        rate += 1;
        drunk += 1;
        empty += 1;
    }
    return drunk;
}

int main(void) {
    const long long count = 64000;
    long long total = 0, check = 0;
    for (long long x = 1; x <= count; x++) {
        long long drunk = max_bottles_drunk(25 * x, 1 + x % 100);
        total += drunk;
        check = (check * 31 + drunk) % 1000000007;
    }
    printf("%lld pairs up to %lld bottles: drunk %lld, checksum %lld\n", count, 25 * count, total, check);
    return 0;
}

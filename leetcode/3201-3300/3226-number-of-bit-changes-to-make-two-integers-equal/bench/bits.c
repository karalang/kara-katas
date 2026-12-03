// LeetCode #3226 -- a change only clears a 1 bit of n, so k must sit
// inside n (n & k == k), and then every bit of n that k lacks is one
// change: the set bits of n ^ k. O(1)
#include <stdint.h>
#include <stdio.h>

static int64_t min_changes(int64_t n, int64_t k) {
    return (n & k) == k ? __builtin_popcountll((uint64_t)(n ^ k)) : -1;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { PAIRS = 100000 };
    static int64_t ns[PAIRS], ks[PAIRS];
    int64_t seed = 3226;
    for (int i = 0; i < PAIRS; i++) {
        int64_t a = next_random(&seed);
        int64_t n = 1 + (a * 32768 + next_random(&seed)) % 1000000;
        a = next_random(&seed);
        int64_t k = 1 + (a * 32768 + next_random(&seed)) % 1000000;
        if (next_random(&seed) % 2 == 0) {
            k = n & k;
            if (k < 1) k = 1;
        }
        ns[i] = n;
        ks[i] = k;
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 200; r++) {
        for (int i = 0; i < PAIRS; i++) {
            int64_t c = min_changes(ns[i], ks[i]);
            total += c;
            check = (check * 31 + c + 2) % 1000000007;
        }
    }
    printf("100000 pairs, 200 rounds: answer sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

// LeetCode #1954 bench: 10^6 calls of the ★ arm, each on the
// `neededApples` up to 10^15 the checksum so far picks.
#include <stdint.h>
#include <stdio.h>

// the apples on the square of half-side n
static int64_t apples(int64_t n) { return 2 * n * (n + 1) * (2 * n + 1); }

// the least half-side whose square holds enough, by binary search
static int64_t minimum_perimeter(int64_t needed) {
    int64_t lo = 1, hi = 100000;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (apples(mid) >= needed) hi = mid; else lo = mid + 1;
    }
    return 8 * lo;
}

int main(void) {
    int64_t check = 0;
    for (int c = 0; c < 1000000; c++) {
        int64_t needed = 1 + check * 1000003 % 1000000000000000LL;
        check = (check * 31 + minimum_perimeter(needed)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

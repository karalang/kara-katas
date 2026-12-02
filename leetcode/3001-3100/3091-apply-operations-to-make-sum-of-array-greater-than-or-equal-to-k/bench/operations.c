// LeetCode #3091 bench -- the ★ arm's mirror: every value x the copies
// may end at, x - 1 increases then ceil(k / x) - 1 duplicates.
#include <stdio.h>

static long long min_operations(long long k) {
    long long best = -1;
    for (long long x = 1; x <= k; x++) {
        long long ops = (x - 1) + (k + x - 1) / x - 1;
        if (best < 0 || ops < best) best = ops;
    }
    return best;
}

int main(void) {
    const long long top = 10000;
    long long check = 0;
    for (long long k = 1; k <= top; k++) check = (check * 31 + min_operations(k)) % 1000000007;
    printf("every k from 1 to %lld: checksum %lld\n", top, check);
    return 0;
}

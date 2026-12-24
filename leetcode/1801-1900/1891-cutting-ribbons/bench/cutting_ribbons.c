// LeetCode #1891 bench -- C: the star arm (binary search the piece
// length, counting with an early stop at k) on 50 rounds of 20000
// ribbons of length 1 to 100000 from the LCG, k = 30000.
#include <stdio.h>

#define N 20000

static int ribbons[N];

static long long pieces(long long len, long long cap) {
    long long count = 0;
    for (int i = 0; i < N; i++) {
        count += ribbons[i] / len;
        if (count >= cap) return count;
    }
    return count;
}

int main(void) {
    long long seed = 1891;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        long long hi = 0;
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            ribbons[i] = 1 + (int)((seed / 65536) % 100000);
            if (ribbons[i] > hi) hi = ribbons[i];
        }
        long long lo = 0;
        while (lo < hi) {
            long long mid = (lo + hi + 1) / 2;
            if (pieces(mid, 30000) >= 30000) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        check = (check * 131 + lo + 1) % 1000000007;
    }
    printf("50 rounds of 20000 ribbons: checksum %lld\n", check);
    return 0;
}

// LeetCode #1908 bench -- C: the star arm (xor over the piles) on
// 200 rounds of 100000 piles of 1 to 100000 stones from the LCG,
// generated and folded in one pass.
#include <stdio.h>

#define N 100000

int main(void) {
    long long seed = 1908;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        long long x = 0;
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            x ^= 1 + (seed / 65536) % 100000;
        }
        long long got = x != 0 ? 1 : 0;
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 rounds of 100000 piles: checksum %lld\n", check);
    return 0;
}

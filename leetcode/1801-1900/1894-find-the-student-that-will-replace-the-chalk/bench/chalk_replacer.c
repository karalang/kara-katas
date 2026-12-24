// LeetCode #1894 bench -- C: the star arm (prefix sums, k modulo the
// round total, binary search) on 50 rounds of 100000 students needing
// 1 to 100 chalk from the LCG, k = 1000000000.
#include <stdio.h>

#define N 100000

static long long prefix[N];

int main(void) {
    long long seed = 1894;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        long long acc = 0;
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            acc += 1 + (seed / 65536) % 100;
            prefix[i] = acc;
        }
        long long rem = 1000000000LL % acc;
        int lo = 0, hi = N;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (prefix[mid] <= rem) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        check = (check * 131 + lo + 1) % 1000000007;
    }
    printf("50 rounds of 100000 students: checksum %lld\n", check);
    return 0;
}

// LeetCode #3536 bench -- C: the star arm
// (one pass keeping the two largest digits)
// on 8000000 values generated in the loop
// from the LCG (seed 3536): each step
// advances seed = (seed * 1103515245 +
// 12345) % 2147483648 and takes n = 10 +
// seed % 999999991, covering the full
// constraint range 10..=10^9. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.
#include <stdio.h>

static long long max_product(long long n) {
    long long x = n;
    long long top = 0;
    long long second = 0;
    while (x > 0) {
        long long d = x % 10;
        if (d > top) {
            second = top;
            top = d;
        } else if (d > second) {
            second = d;
        }
        x /= 10;
    }
    return top * second;
}

int main(void) {
    long long seed = 3536;
    long long check = 0;
    for (long long i = 0; i < 8000000; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        long long n = 10 + seed % 999999991;
        check = (check * 131 + max_product(n)) % 1000000007;
    }
    printf("8000000 values: checksum %lld\n", check);
    return 0;
}

// Mirror of child.kara's bench (the ★ arm).
#include <stdio.h>

static long long number_of_child(long long n, long long k) {
    long long r = k % (2 * (n - 1));
    return r < n ? r : 2 * (n - 1) - r;
}

int main(void) {
    long long total = 0, check = 0;
    for (long long r = 0; r < 9000; r++) {
        for (long long n = 2; n <= 50; n++) {
            for (long long j = 0; j < 50; j++) {
                long long child = number_of_child(n, 1 + (j + r) % 50);
                total += child;
                check = (check * 31 + child + 1) % 1000000007;
            }
        }
    }
    printf("2450 pairs, 9000 rounds: index sum %lld, checksum %lld\n", total, check);
    return 0;
}

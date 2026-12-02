// LeetCode #1884: Egg Drop With 2 Eggs and N Floors -- the bench in C: the
// same ★ algorithm and workload as two_egg_drop.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t two_egg_drop(int64_t n) {
    int64_t k = 0;
    while (k * (k + 1) / 2 < n) k++;
    return k;
}

int main(void) {
    int64_t check = 0;
    for (int64_t call = 0; call < 10000000; call++) {
        int64_t n = 1 + (check * 7 + call) % 1000;
        check = (check * 31 + two_egg_drop(n)) % 1000000007;
    }
    printf("10000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

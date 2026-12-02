/* LeetCode #2579: Count Total Number of Colored Cells -- the ★ arm's
 * closed form, benched; mirrors cells.kara. */
#include <stdint.h>
#include <stdio.h>

static int64_t colored_cells(int64_t n) { return 2 * n * (n - 1) + 1; }

static int64_t seed = 2579;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t check = 0;
    for (int k = 0; k < 20000000; k++) {
        int64_t hi = next_random();
        int64_t n = hi * 32768 % 100000 + next_random() % 2 + 1;
        check = (check * 31 + colored_cells(n)) % 1000000007;
    }
    printf("20000000 values of n to 10^5: checksum %lld\n", (long long)check);
    return 0;
}

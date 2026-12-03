// LeetCode #2698: Find the Punishment Number of an Integer -- benchmark.
// The ★ arm's split of the square by powers of ten. The same workload as
// punish.kara, punish.rs, go-seq/main.go and punish.py.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool splits(int64_t x, int64_t target) {
    if (target < 0) return false;
    if (x == target) return true;
    for (int64_t p = 10; p <= x; p *= 10)
        if (splits(x / p, target - x % p)) return true;
    return false;
}

static int64_t punishment_number(int64_t n) {
    int64_t total = 0;
    for (int64_t i = 1; i <= n; i++)
        if (splits(i * i, i)) total += i * i;
    return total;
}

static int64_t seed = 2698;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t check = 0;
    for (int64_t pass = 0; pass < 500; pass++) {
        int64_t n = next_random() % 10000 + 1;
        check = (check * 1009 + punishment_number(n) + pass) % 1000000007;
    }
    printf("500 passes of n up to 10000: checksum %lld\n", (long long)check);
    return 0;
}

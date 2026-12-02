// LeetCode #2582: Pass the Pillow -- the ★ arm in C, benched: the same
// closed form and the same workload as pillow.kara.

#include <stdint.h>
#include <stdio.h>

static int64_t pass_the_pillow(int64_t n, int64_t time) {
    int64_t crossings = time / (n - 1);
    int64_t rest = time % (n - 1);
    if (crossings % 2 == 0) return 1 + rest;
    return n - rest;
}

static int64_t seed = 2582;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t check = 0;
    for (int i = 0; i < 20000000; i++) {
        int64_t n = next_random() % 999 + 2;
        int64_t time = next_random() % 1000 + 1;
        check = (check * 31 + pass_the_pillow(n, time)) % 1000000007;
    }
    printf("20000000 pairs of n and time to 1000: checksum %lld\n", (long long)check);
    return 0;
}

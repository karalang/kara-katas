// LeetCode #2543 bench, C: the ★ arm (the gcd by Euclid, then one bit
// set) over 1000000 points, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define N 1000000

static int64_t seed = 2543;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t gcd(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int is_reachable(int64_t x, int64_t y) {
    return __builtin_popcountll((uint64_t)gcd(x, y)) == 1;
}

int main(void) {
    static int64_t xs[N], ys[N];
    for (int i = 0; i < N; i++) {
        xs[i] = wide_random() % 1000000000 + 1;
        ys[i] = wide_random() % 1000000000 + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % N;
        for (int64_t i = 0; i < N; i++) {
            int64_t p = (start + i) % N;
            check = (check * 3 + is_reachable(xs[p], ys[p]) + pass) % 1000000007;
        }
    }
    printf("10 passes over 1000000 points: checksum %lld\n", (long long)check);
    return 0;
}

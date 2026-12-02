// LeetCode #2550 bench, C: the ★ arm (2^n - 2 by square-and-multiply
// modulo 10^9 + 7) over 100000 values of n, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define N 100000
#define MOD 1000000007

static int64_t seed = 2550;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t monkey_move(int64_t n) {
    int64_t power = 1, base = 2, e = n;
    while (e > 0) {
        if (e % 2 == 1) power = power * base % MOD;
        base = base * base % MOD;
        e /= 2;
    }
    return (power - 2 + MOD) % MOD;
}

int main(void) {
    static int64_t values[N];
    for (int i = 0; i < N; i++) values[i] = wide_random() % 999999998 + 3;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % N;
        for (int64_t i = 0; i < N; i++) {
            int64_t a = monkey_move(values[(start + i) % N]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    printf("10 passes over 100000 values of n: checksum %lld\n", (long long)check);
    return 0;
}

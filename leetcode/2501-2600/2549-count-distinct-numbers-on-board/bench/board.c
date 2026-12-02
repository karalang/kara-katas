// LeetCode #2549 bench, C: the ★ arm (n - 1 numbers on the board, except
// a lone 1) over 1000000 values of n, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define N 1000000

static int64_t seed = 2549;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t distinct_integers(int64_t n) {
    return n == 1 ? 1 : n - 1;
}

int main(void) {
    static int64_t numbers[N];
    for (int i = 0; i < N; i++) numbers[i] = next_random() % 100 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % N;
        for (int64_t i = 0; i < N; i++) {
            int64_t a = distinct_integers(numbers[(start + i) % N]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    printf("10 passes over 1000000 values of n: checksum %lld\n", (long long)check);
    return 0;
}

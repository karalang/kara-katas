// LeetCode #2919: Minimum Increment Operations to Make Array Beautiful
// -- the bench's C mirror (see increments.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2919;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t draw(void) {
    int64_t hi = next_random();
    return (hi * 32768 + next_random()) % 1000000001;
}

static int64_t min3(int64_t a, int64_t b, int64_t c) {
    int64_t m = a < b ? a : b;
    return m < c ? m : c;
}

static int64_t min_increment_operations(const int64_t *nums, int64_t n, int64_t k) {
    int64_t a = 0, b = 0, c = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t raise = k - nums[i] > 0 ? k - nums[i] : 0;
        int64_t next = raise + min3(a, b, c);
        a = b;
        b = c;
        c = next;
    }
    return min3(a, b, c);
}

int main(void) {
    enum { COUNT = 60, ROUNDS = 10, N = 100000 };
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) cases[(int64_t)c * N + i] = draw();
        ks[c] = draw();
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + min_increment_operations(cases + (int64_t)c * N, N, ks[c]) + round) % 1000000007;
    printf("%d arrays of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}

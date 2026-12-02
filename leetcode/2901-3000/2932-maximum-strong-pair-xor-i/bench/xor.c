// LeetCode #2932: Maximum Strong Pair XOR I -- the bench's C mirror (see
// xor.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2932;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t maximum_strong_pair_xor(const int64_t *nums, int64_t n) {
    int64_t best = 0;
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = 0; j < n; j++) {
            int64_t x = nums[i], y = nums[j];
            int64_t d = x > y ? x - y : y - x;
            int64_t low = x < y ? x : y;
            if (d <= low && (x ^ y) > best) best = x ^ y;
        }
    return best;
}

int main(void) {
    enum { COUNT = 4000, ROUNDS = 12, N = 50 };
    int64_t *arrays = malloc(sizeof(int64_t) * COUNT * N);
    for (int64_t i = 0; i < (int64_t)COUNT * N; i++) arrays[i] = 1 + next_random() % 100;
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + maximum_strong_pair_xor(arrays + (int64_t)c * N, N) + round) % 1000000007;
    printf("%d arrays of 50, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(arrays);
    return 0;
}

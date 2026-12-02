// LeetCode #2980: Check if Bitwise OR Has Trailing Zeros -- the bench twin
// of zeros.kara: two or more even numbers, counted until the second.
#include <stdint.h>
#include <stdio.h>

#define COUNT 100000
#define N 100
#define ROUNDS 20

static int has_trailing_zeros(const int64_t *nums, int n) {
    int even = 0;
    for (int i = 0; i < n; i++)
        if (nums[i] % 2 == 0) {
            even++;
            if (even == 2) return 1;
        }
    return 0;
}

static int64_t seed = 2980;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) {
            int64_t half = next_random() % 50;
            cases[c][i] = next_random() % 50 == 0 ? 2 * half + 2 : 2 * half + 1;
        }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + (has_trailing_zeros(cases[c], N) ? 2 : 1) + round) % 1000000007;
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

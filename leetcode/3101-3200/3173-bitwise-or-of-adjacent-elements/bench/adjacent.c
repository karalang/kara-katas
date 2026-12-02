// Mirror of adjacent.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3173;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

#define COUNT 40000
#define N 100

// writes the n - 1 ORs into answer, which the caller allocates
static void or_array(const int64_t *nums, int64_t n, int64_t *answer) {
    for (int64_t i = 0; i < n - 1; i++) answer[i] = nums[i] | nums[i + 1];
}

int main(void) {
    static int64_t arrays[COUNT][N];
    for (int a = 0; a < COUNT; a++) {
        for (int i = 0; i < N; i++) arrays[a][i] = next_random() % 101;
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 6; r++) {
        for (int a = 0; a < COUNT; a++) {
            int64_t *answer = malloc((N - 1) * sizeof(int64_t));
            or_array(arrays[a], N, answer);
            for (int i = 0; i < N - 1; i++) {
                total += answer[i];
                check = (check * 31 + answer[i]) % 1000000007;
            }
            free(answer);
        }
    }
    printf("40000 arrays of 100 values, 6 rounds: ORs sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}

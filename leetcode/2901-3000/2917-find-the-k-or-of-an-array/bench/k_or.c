// LeetCode #2917: Find the K-or of an Array -- the bench's C mirror (see
// k_or.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2917;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t find_k_or(const int64_t *nums, int64_t n, int64_t k) {
    int64_t answer = 0;
    for (int64_t bit = 0; bit < 31; bit++) {
        int64_t count = 0;
        for (int64_t i = 0; i < n; i++)
            if ((nums[i] >> bit) & 1) count++;
        if (count >= k) answer |= (int64_t)1 << bit;
    }
    return answer;
}

int main(void) {
    enum { COUNT = 4000, ROUNDS = 30, N = 50 };
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t odds = 2 + next_random() % 7;
        for (int i = 0; i < N; i++) {
            int64_t x = 0;
            for (int bit = 0; bit < 31; bit++)
                if (next_random() % odds == 0) x |= (int64_t)1 << bit;
            cases[(int64_t)c * N + i] = x;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int64_t c = 0; c < COUNT; c++) {
            int64_t k = 1 + (c + round * 7) % N;
            check = (check * 31 + find_k_or(cases + c * N, N, k)) % 1000000007;
        }
    printf("%d arrays of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}

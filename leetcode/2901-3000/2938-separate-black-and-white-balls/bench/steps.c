// LeetCode #2938 bench -- mirror of steps.kara: walking the row, each
// white ball adds the black balls seen so far.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t minimum_steps(const char *s, int64_t n) {
    int64_t black = 0, steps = 0;
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == '1')
            black += 1;
        else
            steps += black;
    }
    return steps;
}

static int64_t seed = 2938;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 40, rounds = 30;
    char *cases = malloc((size_t)count * N);
    for (int c = 0; c < count; c++) {
        int64_t chance = 1 + next_random() % 99;
        for (int i = 0; i < N; i++) cases[(int64_t)c * N + i] = next_random() % 100 < chance ? '1' : '0';
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + minimum_steps(cases + (int64_t)c * N, N) + round) % 1000000007;
    printf("%d rows of 100000, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(cases);
    return 0;
}

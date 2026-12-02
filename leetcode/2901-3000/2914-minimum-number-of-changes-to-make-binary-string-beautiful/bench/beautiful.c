// LeetCode #2914: Minimum Number of Changes to Make Binary String
// Beautiful -- the bench's C mirror (see beautiful.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2914;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t min_changes(const char *b, int64_t n) {
    int64_t changes = 0;
    for (int64_t i = 0; i < n; i += 2)
        if (b[i] != b[i + 1]) changes++;
    return changes;
}

int main(void) {
    enum { COUNT = 400, ROUNDS = 10, N = 100000 };
    char *cases = malloc((size_t)COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t mean = 1 + next_random() % 20;
        int64_t bit = next_random() % 2;
        for (int i = 0; i < N; i++) {
            if (next_random() % mean == 0) bit = 1 - bit;
            cases[(int64_t)c * N + i] = bit == 0 ? '0' : '1';
        }
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t changes = min_changes(cases + (int64_t)c * N, N);
            total += changes;
            check = (check * 31 + changes + round) % 1000000007;
        }
    printf("%d strings of %d, %d rounds: changes total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    free(cases);
    return 0;
}

// LeetCode #2957: Remove Adjacent Almost-Equal Characters -- C mirror of
// almost.kara (★): greedy, the right letter of each almost-equal pair
// changed and the scan jumping past it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { COUNT = 200000, ROUNDS = 3, N = 100 };

static int64_t remove_almost_equal_characters(const char *s, int64_t n) {
    int64_t changes = 0, i = 1;
    while (i < n) {
        if (llabs((int64_t)s[i] - (int64_t)s[i - 1]) <= 1) {
            changes++;
            i += 2;
        } else {
            i++;
        }
    }
    return changes;
}

static int64_t seed = 2957;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    char *words = malloc((size_t)COUNT * N);
    for (size_t k = 0; k < (size_t)COUNT * N; k++) words[k] = "abcde"[next_random() % 5];
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + remove_almost_equal_characters(words + (size_t)c * N, N) + round) % 1000000007;
    printf("%d words of 100 letters, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(words);
    return 0;
}

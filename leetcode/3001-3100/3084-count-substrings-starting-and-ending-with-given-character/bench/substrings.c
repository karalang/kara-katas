// LeetCode #3084 bench -- the ★ arm's mirror: count the places holding c,
// then m (m + 1) / 2.
#include <stdio.h>
#include <stdlib.h>

static long long count_substrings(const char *s, long n, char c) {
    long long m = 0;
    for (long i = 0; i < n; i++)
        if (s[i] == c) m++;
    return m * (m + 1) / 2;
}

static long long seed = 3084;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 20, rounds = 3;
    const long size = 1000000;
    const char *letters = "abcde";
    char **cases = malloc(sizeof(char *) * count);
    for (int k = 0; k < count; k++) {
        cases[k] = malloc(size);
        for (long j = 0; j < size; j++) cases[k][j] = letters[next_random() % 5];
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int i = 0; i < count; i++)
            check = (check * 31 + count_substrings(cases[i], size, letters[(i + round) % 5]) % 1000000007) % 1000000007;
    printf("%d strings of %ld letters, %d rounds: checksum %lld\n", count, size, rounds, check);
    for (int k = 0; k < count; k++) free(cases[k]);
    free(cases);
    return 0;
}

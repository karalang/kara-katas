// LeetCode #3110 bench -- the ★ arm: the bytes beside their own tail,
// each pair's absolute difference summed.
#include <stdio.h>
#include <stdlib.h>

static long long score_of_string(const char *s, long n) {
    long long score = 0;
    for (long i = 0; i + 1 < n; i++) score += llabs((long long)s[i] - (long long)s[i + 1]);
    return score;
}

static long long seed = 3110;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 12;
    const long n = 1000000;
    char *cases = malloc((size_t)count * n);
    for (long j = 0; j < (long)count * n; j++) cases[j] = (char)('a' + next_random() % 26);
    long long check = 0;
    for (int c = 0; c < count; c++) check = (check * 31 + score_of_string(cases + (long)c * n, n)) % 1000000007;
    printf("%d strings of %ld letters: checksum %lld\n", count, n, check);
    free(cases);
    return 0;
}

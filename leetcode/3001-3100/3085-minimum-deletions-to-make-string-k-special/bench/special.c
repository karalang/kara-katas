// LeetCode #3085 bench -- the ★ arm's mirror: each present count tried as
// the floor; fewer copies go whole, more than floor + k are cut to it.
#include <stdio.h>
#include <stdlib.h>

static long long minimum_deletions(const char *word, long n, long long k) {
    long long counts[26] = {0};
    for (long i = 0; i < n; i++) counts[word[i] - 'a']++;
    long long best = n;
    for (int x = 0; x < 26; x++) {
        long long floor = counts[x];
        if (floor == 0) continue;
        long long deleted = 0;
        for (int y = 0; y < 26; y++) {
            long long f = counts[y];
            if (f < floor) deleted += f;
            else if (f > floor + k) deleted += f - floor - k;
        }
        if (deleted < best) best = deleted;
    }
    return best;
}

static long long seed = 3085;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 8, rounds = 12;
    const long size = 500000;
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    char **cases = malloc(sizeof(char *) * count);
    for (int c = 0; c < count; c++) {
        cases[c] = malloc(size);
        for (long j = 0; j < size; j++) {
            long long a = next_random() % 26;
            long long b = next_random() % 26;
            cases[c][j] = letters[a < b ? a : b];
        }
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int i = 0; i < count; i++) {
            long long k = (i * 1000 + round * 7919) % 50000;
            check = (check * 31 + minimum_deletions(cases[i], size, k)) % 1000000007;
        }
    printf("%d strings of %ld letters, %d rounds: checksum %lld\n", count, size, rounds, check);
    for (int c = 0; c < count; c++) free(cases[c]);
    free(cases);
    return 0;
}

// LeetCode #3014: Minimum Number of Pushes to Type Word I -- the bench
// twin of pushes.kara: the i-th letter, from 0, costs i / 8 + 1 pushes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t minimum_pushes(const char *word) {
    int64_t n = (int64_t)strlen(word), total = 0;
    for (int64_t i = 0; i < n; i++) total += i / 8 + 1;
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 200000, rounds = 20;
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    int64_t seed = 3014;
    char **words = malloc(count * sizeof(char *));
    for (int64_t c = 0; c < count; c++) {
        int64_t start = next_random(&seed) % 26;
        int64_t n = 1 + next_random(&seed) % 26;
        words[c] = malloc(n + 1);
        for (int64_t i = 0; i < n; i++) words[c][i] = alphabet[(start + i) % 26];
        words[c][n] = 0;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + minimum_pushes(words[c]) + round) % 1000000007;
    printf("%lld words, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) free(words[c]);
    free(words);
    return 0;
}

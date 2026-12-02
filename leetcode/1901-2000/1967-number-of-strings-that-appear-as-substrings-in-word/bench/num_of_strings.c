// LeetCode #1967 bench: 100 words of 100 letters from `ab` drawn once, each
// with 100 patterns, 50 pieces of the word and 50 random strings of up to
// 100 letters; then 20000 calls of the ★ arm, each on the word and patterns
// the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long num_of_strings(char **patterns, int m, const char *word) {
    // each pattern tested with `strstr`, the patterns that pass counted
    long long count = 0;
    for (int i = 0; i < m; i++) {
        if (strstr(word, patterns[i]) != NULL) count++;
    }
    return count;
}

static long long seed = 1967;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char *random_word(long long n) {
    char *w = malloc(n + 1);
    for (long long i = 0; i < n; i++) w[i] = 'a' + next_random() % 2;
    w[n] = 0;
    return w;
}

int main(void) {
    char *words[100];
    char *sets[100][100];
    for (int s = 0; s < 100; s++) {
        char *word = random_word(100);
        for (int p = 0; p < 50; p++) {
            long long i = next_random() % 100;
            long long j = i + 1 + next_random() % (100 - i);
            char *piece = malloc(j - i + 1);
            memcpy(piece, word + i, j - i);
            piece[j - i] = 0;
            sets[s][p] = piece;
        }
        for (int p = 50; p < 100; p++) {
            long long len = 1 + next_random() % 100;
            sets[s][p] = random_word(len);
        }
        words[s] = word;
    }
    long long check = 0;
    for (int r = 0; r < 20000; r++) {
        int k = check % 100;
        check = (check * 31 + num_of_strings(sets[k], 100, words[k])) % 1000000007;
    }
    printf("20000 calls: checksum %lld\n", check);
    for (int s = 0; s < 100; s++) {
        for (int p = 0; p < 100; p++) free(sets[s][p]);
        free(words[s]);
    }
    return 0;
}

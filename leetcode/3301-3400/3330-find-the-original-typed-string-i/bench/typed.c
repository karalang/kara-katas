// LeetCode #3330 -- the bench in C, the ★ arm: the word itself, and one
// more possible original for each letter equal to the one before it.
// Every 100-letter word of a text of 1000000 letters, each copied out
// into a fresh `malloc`ed string as the ★ arm's `substring` does.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t possible_string_count(const char *word, int64_t n) {
    int64_t count = 1;
    for (int64_t i = 1; i < n; i++)
        if (word[i] == word[i - 1]) count++;
    return count;
}

static int64_t seed = 3330;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // a text of 1000000 letters from the first 3, drawn at random, and
    // every word of 100 letters in it, the constraints' most, each copied
    // out and counted
    enum { N = 1000000, W = 100 };
    static char text[N + 1];
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    for (int i = 0; i < N; i++) text[i] = letters[next_random() % 3];
    text[N] = 0;
    int64_t words = 0, total = 0, check = 0;
    for (int64_t i = 0; i + W <= N; i++) {
        char *word = malloc(W + 1);
        memcpy(word, text + i, W);
        word[W] = 0;
        int64_t count = possible_string_count(word, W);
        free(word);
        words++;
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    printf("%lld words of 100 letters: sum %lld, checksum %lld\n", (long long)words, (long long)total,
           (long long)check);
    return 0;
}

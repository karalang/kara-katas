// LeetCode #2586: Count the Number of Vowel Strings in Range -- the ★ arm
// in C, benched: the same end test and the same workload as vowels.kara,
// each word a NUL-terminated string of its own.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define WORDS 100000

static int is_vowel(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

static int64_t vowel_strings(char **words, int64_t left, int64_t right) {
    int64_t count = 0;
    for (int64_t i = left; i <= right; i++) {
        const char *word = words[i];
        if (is_vowel(word[0]) && is_vowel(word[strlen(word) - 1])) count++;
    }
    return count;
}

static int64_t seed = 2586;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static char *random_word(int64_t len) {
    static const char vowels[] = "aeiou";
    static const char letters[] = "abcdefghijklmnopqrstuvwxyz";
    char *word = malloc(len + 1);
    for (int64_t i = 0; i < len; i++) {
        if (next_random() % 2 == 0) word[i] = vowels[next_random() % 5];
        else word[i] = letters[next_random() % 26];
    }
    word[len] = 0;
    return word;
}

int main(void) {
    static char *lists[4][WORDS];
    for (int l = 0; l < 4; l++)
        for (int i = 0; i < WORDS; i++) lists[l][i] = random_word(next_random() % 10 + 1);
    int64_t count = 4, check = 0;
    for (int64_t pass = 0; pass < 50; pass++) {
        for (int l = 0; l < 4; l++) {
            int64_t at = wide() % WORDS;
            free(lists[l][at]);
            lists[l][at] = random_word(next_random() % 10 + 1);
        }
        int64_t start = check % count;
        for (int64_t i = 0; i < count; i++) {
            int64_t a = wide() % WORDS, b = wide() % WORDS;
            int64_t lo = a < b ? a : b, hi = a < b ? b : a;
            check = (check * 31 + vowel_strings(lists[(start + i) % count], lo, hi) + pass) % 1000000007;
        }
    }
    printf("50 passes over 4 lists of 100000 words: checksum %lld\n", (long long)check);
    for (int l = 0; l < 4; l++)
        for (int i = 0; i < WORDS; i++) free(lists[l][i]);
    return 0;
}

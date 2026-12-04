// LeetCode #3335 -- the bench in C, the ★ arm: a count for each letter,
// moved on one transformation at a time: every letter's count goes to
// the next letter, and the `z`s become as many `a`s and as many `b`s
// besides. The length is the sum of the counts at the end.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define WORDS 54
#define LETTERS 100000

static int64_t length_after_transformations(const char *s, int64_t n, int64_t t) {
    int64_t count[26] = {0};
    for (int64_t i = 0; i < n; i++) count[s[i] - 'a']++;
    for (int64_t step = 0; step < t; step++) {
        int64_t next[26] = {0};
        for (int c = 0; c < 25; c++) next[c + 1] = count[c];
        next[0] = count[25];
        next[1] = (next[1] + count[25]) % MOD;
        memcpy(count, next, sizeof count);
    }
    int64_t sum = 0;
    for (int c = 0; c < 26; c++) sum = (sum + count[c]) % MOD;
    return sum;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 54 words of 100000 letters with 100000 transformations, the
    // constraints' most, all drawn before any is answered, each from a
    // low letter of `a` to `y` to `z`
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    int64_t seed = 3335;
    char *words[WORDS];
    for (int w = 0; w < WORDS; w++) {
        int64_t low = next_random(&seed) % 25;
        words[w] = malloc(LETTERS + 1);
        for (int i = 0; i < LETTERS; i++) words[w][i] = letters[low + next_random(&seed) % (26 - low)];
        words[w][LETTERS] = 0;
    }
    int64_t total = 0, check = 0;
    for (int w = 0; w < WORDS; w++) {
        int64_t length = length_after_transformations(words[w], LETTERS, 100000);
        total += length;
        check = (check * 31 + length) % 1000000007;
    }
    printf("%d words of 100000 letters: sum %lld, checksum %lld\n", WORDS, (long long)total, (long long)check);
    for (int w = 0; w < WORDS; w++) free(words[w]);
    return 0;
}

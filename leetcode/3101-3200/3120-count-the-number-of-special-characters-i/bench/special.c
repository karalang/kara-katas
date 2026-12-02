// LeetCode #3120 bench -- the ★ arm: two tables of 26 flags, one per
// case; a letter is special when both of its flags are up.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t number_of_special_chars(const char *word, int64_t n) {
    bool lower[26] = {false}, upper[26] = {false};
    for (int64_t i = 0; i < n; i++) {
        char c = word[i];
        if (c >= 'a' && c <= 'z') lower[c - 'a'] = true;
        else upper[c - 'A'] = true;
    }
    int64_t count = 0;
    for (int i = 0; i < 26; i++)
        if (lower[i] && upper[i]) count++;
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 20, n = 200000, seed = 3120;
    char **words = malloc(sizeof(char *) * (size_t)count);
    for (int64_t w = 0; w < count; w++) {
        int64_t span = 26 - w % 26, upper = w % 11;
        words[w] = malloc((size_t)n);
        for (int64_t i = 0; i < n; i++) {
            int64_t letter = next_random(&seed) % span;
            int64_t base = next_random(&seed) % 10 < upper ? 65 : 97;
            words[w][i] = (char)(base + letter);
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 5; r++)
        for (int64_t w = 0; w < count; w++) check = (check * 31 + number_of_special_chars(words[w], n)) % 1000000007;
    printf("%lld words of %lld letters, 5 rounds: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t w = 0; w < count; w++) free(words[w]);
    free(words);
    return 0;
}

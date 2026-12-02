// LeetCode #3121 bench -- the ★ arm: the last lower-case and the first
// upper-case place of each letter; special when the first comes first.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t number_of_special_chars(const char *word, int64_t n) {
    int64_t last_lower[26], first_upper[26];
    for (int i = 0; i < 26; i++) last_lower[i] = first_upper[i] = -1;
    for (int64_t i = 0; i < n; i++) {
        char c = word[i];
        if (c >= 'a' && c <= 'z') last_lower[c - 'a'] = i;
        else if (first_upper[c - 'A'] == -1) first_upper[c - 'A'] = i;
    }
    int64_t count = 0;
    for (int i = 0; i < 26; i++)
        if (last_lower[i] != -1 && first_upper[i] != -1 && last_lower[i] < first_upper[i]) count++;
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void word(char *out, int64_t n, int64_t span, int64_t upper, int64_t *seed) {
    for (int64_t i = 0; i < n; i++) {
        int64_t letter = next_random(seed) % span;
        int64_t base = next_random(seed) % 1000 < upper ? 65 : 97;
        out[i] = (char)(base + letter);
    }
}

int main(void) {
    int64_t count = 20, n = 200000, seed = 3121;
    char **words = malloc(sizeof(char *) * (size_t)count);
    for (int64_t w = 0; w < count; w++) {
        int64_t span = 26 - w % 20, stray = w % 4;
        words[w] = malloc((size_t)n);
        word(words[w], n / 2, span, stray, &seed);
        word(words[w] + n / 2, n / 2, span, 1000 - stray, &seed);
    }
    int64_t check = 0;
    for (int r = 0; r < 10; r++)
        for (int64_t w = 0; w < count; w++) check = (check * 31 + number_of_special_chars(words[w], n)) % 1000000007;
    printf("%lld words of %lld letters, 10 rounds: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t w = 0; w < count; w++) free(words[w]);
    free(words);
    return 0;
}

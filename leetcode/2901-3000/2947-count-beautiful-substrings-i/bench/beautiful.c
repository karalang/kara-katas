// LeetCode #2947: Count Beautiful Substrings I -- C mirror of
// beautiful.kara (★): every start, the substring grown one letter at a
// time with its vowels and consonants counted as it goes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int is_vowel(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

static int64_t beautiful_substrings(const char *s, int64_t n, int64_t k) {
    int64_t count = 0;
    for (int64_t start = 0; start < n; start++) {
        int64_t vowels = 0, consonants = 0;
        for (int64_t end = start; end < n; end++) {
            if (is_vowel(s[end])) vowels++;
            else consonants++;
            if (vowels == consonants && vowels * consonants % k == 0) count++;
        }
    }
    return count;
}

static int64_t seed = 2947;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 120, rounds = 3;
    const char *alphabet = "abecidofug";
    char *texts = malloc(1000 * count);
    int64_t *ks = malloc(sizeof(int64_t) * count);
    for (int64_t c = 0; c < count; c++) {
        for (int j = 0; j < 1000; j++) texts[c * 1000 + j] = alphabet[next_random() % 10];
        ks[c] = 1 + next_random() % 100;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + beautiful_substrings(texts + c * 1000, 1000, ks[c]) + round) % 1000000007;
    printf("%lld strings of 1000 letters, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(texts); free(ks);
    return 0;
}

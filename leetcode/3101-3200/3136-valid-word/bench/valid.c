// LeetCode #3136 -- the ★ arm in C: one pass with two flags; any
// character that is neither a letter nor a digit ends it at once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int is_valid(const char *word, int64_t n) {
    if (n < 3) return 0;
    int vowel = 0, consonant = 0;
    for (int64_t i = 0; i < n; i++) {
        char c = word[i];
        if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
            if (strchr("aeiouAEIOU", c)) vowel = 1;
            else consonant = 1;
        } else if (!(c >= '0' && c <= '9')) {
            return 0;
        }
    }
    return vowel && consonant;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const char *pools[3] = {"aeiouAEIOUbcdxyzBCDXYZ", "aEbC0123456789", "aeIOUbcdXYZ0189@#$"};
    int64_t seed = 3136;
    static char words[100000][21];
    static int64_t lengths[100000];
    for (int w = 0; w < 100000; w++) {
        const char *pool = pools[next_random(&seed) % 3];
        int64_t size = (int64_t)strlen(pool);
        int64_t n = 1 + next_random(&seed) % 20;
        for (int64_t i = 0; i < n; i++) words[w][i] = pool[next_random(&seed) % size];
        lengths[w] = n;
    }
    int64_t check = 0;
    for (int r = 0; r < 50; r++)
        for (int64_t place = 0; place < 100000; place++)
            if (is_valid(words[place], lengths[place])) check = (check * 31 + place) % 1000000007;
    printf("100000 words, 50 rounds: checksum %lld\n", (long long)check);
    return 0;
}

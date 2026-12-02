// LeetCode #3138 -- the ★ arm in C: the divisors of n tried from the
// smallest, every block's letter counts compared with the first block's.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t min_anagram_length(const char *s, int64_t n) {
    for (int64_t length = 1; length <= n; length++) {
        if (n % length != 0) continue;
        int64_t first[26] = {0};
        for (int64_t i = 0; i < length; i++) first[s[i] - 'a']++;
        int fits = 1;
        for (int64_t start = length; fits && start < n; start += length) {
            int64_t block[26] = {0};
            for (int64_t i = start; i < start + length; i++) block[s[i] - 'a']++;
            fits = memcmp(block, first, sizeof first) == 0;
        }
        if (fits) return length;
    }
    return n;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static char *anagrams(int64_t length, int64_t copies, int64_t letters, int64_t *seed) {
    char *t = malloc(length), *copy = malloc(length), *out = malloc(length * copies);
    for (int64_t i = 0; i < length; i++) t[i] = (char)(97 + next_random(seed) % letters);
    for (int64_t c = 0; c < copies; c++) {
        memcpy(copy, t, length);
        for (int64_t i = length - 1; i >= 1; i--) {
            int64_t j = next_random(seed) % (i + 1);
            char x = copy[i]; copy[i] = copy[j]; copy[j] = x;
        }
        memcpy(out + c * length, copy, length);
    }
    free(t);
    free(copy);
    return out;
}

int main(void) {
    const int64_t lengths[12] = {1, 2, 4, 5, 8, 10, 20, 25, 40, 100, 1000, 50000};
    int64_t seed = 3138;
    char *strings[12];
    for (int k = 0; k < 12; k++) strings[k] = anagrams(lengths[k], 100000 / lengths[k], 3, &seed);
    int64_t check = 0;
    for (int r = 0; r < 30; r++)
        for (int k = 0; k < 12; k++) check = (check * 31 + min_anagram_length(strings[k], 100000)) % 1000000007;
    printf("12 strings of 100000 letters, 30 rounds: checksum %lld\n", (long long)check);
    for (int k = 0; k < 12; k++) free(strings[k]);
    return 0;
}

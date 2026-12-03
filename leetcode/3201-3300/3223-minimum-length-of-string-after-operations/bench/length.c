// LeetCode #3223 -- count each letter: an operation removes two copies
// of one letter and keeps a third between them, so a letter seen c
// times can be brought down to 1 when c is odd and to 2 when c is even
// and not zero, and no lower. The counts kept in an array of 26. O(n)
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t minimum_length(const char *s, int64_t n) {
    int64_t counts[26] = {0};
    for (int64_t i = 0; i < n; i++) counts[s[i] - 'a']++;
    int64_t total = 0;
    for (int k = 0; k < 26; k++) total += counts[k] == 0 ? 0 : counts[k] % 2 == 1 ? 1 : 2;
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { STRINGS = 20, LETTERS = 200000 };
    int64_t seed = 3223;
    char *strings[STRINGS];
    for (int i = 0; i < STRINGS; i++) {
        int64_t alphabet = 1 + next_random(&seed) % 26;
        strings[i] = malloc(LETTERS + 1);
        for (int j = 0; j < LETTERS; j++) strings[i][j] = (char)(97 + next_random(&seed) % alphabet);
        strings[i][LETTERS] = 0;
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 10; r++) {
        for (int i = 0; i < STRINGS; i++) {
            int64_t length = minimum_length(strings[i], LETTERS);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    printf("20 strings of 200000 letters, 10 rounds: length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int i = 0; i < STRINGS; i++) free(strings[i]);
    return 0;
}

// LeetCode #3019: Number of Changing Keys -- the bench twin of
// keys.kara: the string lowered once, and every pair of neighbours that
// differ counted.
#include <ctype.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t count_key_changes(const char *s) {
    size_t n = strlen(s);
    char *low = malloc(n + 1);
    for (size_t i = 0; i < n; i++) low[i] = (char)tolower((unsigned char)s[i]);
    low[n] = 0;
    int64_t changes = 0;
    for (size_t i = 1; i < n; i++)
        if (low[i] != low[i - 1]) changes++;
    free(low);
    return changes;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 100000, n = 100, rounds = 10;
    const char *letters = "abcABC";
    int64_t seed = 3019;
    char **strings = malloc(count * sizeof(char *));
    for (int64_t c = 0; c < count; c++) {
        strings[c] = malloc(n + 1);
        for (int64_t i = 0; i < n; i++) strings[c][i] = letters[next_random(&seed) % 6];
        strings[c][n] = 0;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + count_key_changes(strings[c]) + round) % 1000000007;
    printf("%lld strings of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) free(strings[c]);
    free(strings);
    return 0;
}

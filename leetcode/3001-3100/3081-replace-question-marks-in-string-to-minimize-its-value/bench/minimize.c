// LeetCode #3081 bench -- the ★ arm: each question mark takes the
// letter used least so far, the smallest on a tie; the chosen letters
// are sorted and written into the marks left to right.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int by_char(const void *a, const void *b) { return *(const char *)a - *(const char *)b; }

static void minimize_string_value(const char *s, int n, char *out, char *chosen) {
    long long count[26] = {0};
    for (int i = 0; i < n; i++)
        if (s[i] != '?') count[s[i] - 'a']++;
    int q = 0;
    for (int i = 0; i < n; i++)
        if (s[i] == '?') {
            int best = 0;
            for (int l = 1; l < 26; l++)
                if (count[l] < count[best]) best = l;
            count[best]++;
            chosen[q++] = (char)('a' + best);
        }
    qsort(chosen, q, 1, by_char);
    int next = 0;
    for (int i = 0; i < n; i++) out[i] = s[i] == '?' ? chosen[next++] : s[i];
    out[n] = '\0';
}

int main(void) {
    int count = 20, size = 100000, rounds = 4;
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    long long seed = 3081;
    char *cases = malloc((size_t)count * (size + 1));
    char *out = malloc(size + 1);
    char *chosen = malloc(size);
    for (int c = 0; c < count; c++) {
        char *s = cases + (size_t)c * (size + 1);
        for (int i = 0; i < size; i++) s[i] = next_random(&seed) % 2 == 0 ? '?' : letters[next_random(&seed) % 26];
        s[size] = '\0';
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++) {
            minimize_string_value(cases + (size_t)c * (size + 1), size, out, chosen);
            for (int i = 0; i < size; i++) check = (check * 131 + (unsigned char)out[i]) % 1000000007;
            check = (check * 131 + 1 + round) % 1000000007;
        }
    printf("%d strings of %d letters, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(cases);
    free(out);
    free(chosen);
    return 0;
}

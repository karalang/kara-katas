// LeetCode #3104 bench -- the ★ arm's mirror: from each letter's first
// occurrence the substring grows right, its end pushed out to the last
// occurrence of each letter it takes in, dying on a letter seen before
// the start.
#include <stdio.h>
#include <stdlib.h>

static long long max_substring_length(const char *s, long n) {
    long first[26], last[26];
    for (int c = 0; c < 26; c++) first[c] = last[c] = -1;
    for (long i = 0; i < n; i++) {
        int c = s[i] - 'a';
        if (first[c] < 0) first[c] = i;
        last[c] = i;
    }
    long long best = -1;
    for (int c = 0; c < 26; c++) {
        long start = first[c];
        if (start < 0) continue;
        long end = last[c];
        for (long i = start; i < n; i++) {
            int letter = s[i] - 'a';
            if (first[letter] < start) break;
            if (last[letter] > end) end = last[letter];
            if (i == end && end - start + 1 < n && end - start + 1 > best) best = end - start + 1;
        }
    }
    return best;
}

static long long seed = 3104;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 24;
    const long size = 240000;
    char **cases = malloc(sizeof(char *) * count);
    for (int r = 0; r < count; r++) {
        // 12 blocks, block b of the letters 2b and 2b + 1, and string r
        // with a letter of block r % 12 written once more at the end
        char *s = malloc(size + 2);
        long at = 0;
        for (int b = 0; b < 12; b++)
            for (long j = 0; j < size / 12; j++) s[at++] = (char)('a' + 2 * b + next_random() % 2);
        s[at++] = (char)('a' + 2 * (r % 12));
        s[at] = 0;
        cases[r] = s;
    }
    long long check = 0;
    for (int r = 0; r < count; r++) check = (check * 31 + max_substring_length(cases[r], size + 1) + 1) % 1000000007;
    printf("%d strings of %ld letters: checksum %lld\n", count, size + 1, check);
    for (int r = 0; r < count; r++) free(cases[r]);
    free(cases);
    return 0;
}

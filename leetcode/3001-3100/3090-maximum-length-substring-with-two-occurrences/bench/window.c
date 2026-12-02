// LeetCode #3090 bench -- the ★ arm's mirror: a sliding window with
// counts in `[26]`, shrunk while the new letter has three copies.
#include <stdio.h>
#include <stdlib.h>

static long long maximum_length_substring(const char *s, long n) {
    long long counts[26] = {0};
    long left = 0;
    long long best = 0;
    for (long right = 0; right < n; right++) {
        int c = s[right] - 'a';
        counts[c]++;
        while (counts[c] > 2) {
            counts[s[left] - 'a']--;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}

static long long seed = 3090;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 12;
    const long size = 1000000;
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    char **cases = malloc(sizeof(char *) * count);
    for (int i = 0; i < count; i++) {
        // the alphabet's size grows with the string: 4 letters up to 26
        long long size_of = 4 + 2 * i;
        cases[i] = malloc(size);
        for (long j = 0; j < size; j++) cases[i][j] = letters[next_random() % size_of];
    }
    long long check = 0;
    for (int i = 0; i < count; i++)
        check = (check * 31 + maximum_length_substring(cases[i], size)) % 1000000007;
    printf("%d strings of %ld letters: checksum %lld\n", count, size, check);
    for (int i = 0; i < count; i++) free(cases[i]);
    free(cases);
    return 0;
}

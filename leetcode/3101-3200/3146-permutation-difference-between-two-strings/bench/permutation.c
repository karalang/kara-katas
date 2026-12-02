// LeetCode #3146 -- the ★ arm in C: each letter's place in s noted in
// an array of 26, then t walked once, summing how far each letter moved.
#include <stdint.h>
#include <stdio.h>

static int64_t find_permutation_difference(const char *s, const char *t, int n) {
    int64_t place[26] = {0};
    for (int i = 0; i < n; i++) place[s[i] - 'a'] = i;
    int64_t total = 0;
    for (int j = 0; j < n; j++) {
        int64_t d = place[t[j] - 'a'] - j;
        total += d < 0 ? -d : d;
    }
    return total;
}

static int64_t seed = 3146;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void shuffled(const char *letters, char *out) {
    for (int k = 0; k < 26; k++) out[k] = letters[k];
    int i = 26;
    while (i > 1) {
        int j = (int)(next_random() % i);
        i--;
        char c = out[i];
        out[i] = out[j];
        out[j] = c;
    }
}

int main(void) {
    char all[26];
    for (int i = 0; i < 26; i++) all[i] = (char)('a' + i);
    static char s[10000][26], t[10000][26];
    for (int p = 0; p < 10000; p++) {
        shuffled(all, s[p]);
        shuffled(all, t[p]);
    }
    int64_t check = 0;
    for (int r = 0; r < 100; r++)
        for (int p = 0; p < 10000; p++)
            check = (check * 31 + find_permutation_difference(s[p], t[p], 26)) % 1000000007;
    printf("10000 pairs of 26 letters, 100 rounds: checksum %lld\n", (long long)check);
    return 0;
}

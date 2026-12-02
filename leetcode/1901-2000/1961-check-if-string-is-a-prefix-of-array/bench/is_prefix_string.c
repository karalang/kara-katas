// LeetCode #1961 bench: 100 lists of 100 random words of 1 to 20 letters
// built once, each with five strings to try, the first 10, 30 and 50 words
// joined, the 50 joined less a letter, and a random 500 letters; then
// 10^6 calls of the ★ arm, each on the list and string the checksum so far
// picks.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdbool.h>

// the words joined one at a time into a growing buffer, `s` compared once
// the joined text is as long as it
static bool is_prefix_string(const char *s, char **words, int n) {
    size_t slen = strlen(s), len = 0, cap = 64;
    char *joined = malloc(cap);
    bool result = false;
    for (int i = 0; i < n; i++) {
        size_t wl = strlen(words[i]);
        if (len + wl + 1 > cap) {
            while (len + wl + 1 > cap) cap *= 2;
            joined = realloc(joined, cap);
        }
        memcpy(joined + len, words[i], wl);
        len += wl;
        if (len >= slen) {
            result = len == slen && memcmp(joined, s, slen) == 0;
            free(joined);
            return result;
        }
    }
    free(joined);
    return false;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static char *random_word(int64_t *seed, int64_t n) {
    char *w = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) w[i] = 'a' + next_random(seed) % 26;
    w[n] = 0;
    return w;
}

static char *join(char **words, int k) {
    size_t total = 0;
    for (int i = 0; i < k; i++) total += strlen(words[i]);
    char *out = malloc(total + 1);
    size_t at = 0;
    for (int i = 0; i < k; i++) {
        size_t wl = strlen(words[i]);
        memcpy(out + at, words[i], wl);
        at += wl;
    }
    out[at] = 0;
    return out;
}

int main(void) {
    int64_t seed = 1961;
    static char *lists[100][100];
    static char *queries[100][5];
    for (int t = 0; t < 100; t++) {
        for (int i = 0; i < 100; i++) {
            int64_t len = 1 + next_random(&seed) % 20;
            lists[t][i] = random_word(&seed, len);
        }
        char *fifty = join(lists[t], 50);
        queries[t][0] = join(lists[t], 10);
        queries[t][1] = join(lists[t], 30);
        queries[t][2] = fifty;
        queries[t][3] = strdup(fifty);
        queries[t][3][strlen(fifty) - 1] = 0;
        queries[t][4] = random_word(&seed, 500);
    }
    int64_t check = 0;
    for (int c = 0; c < 1000000; c++) {
        int i = check % 100;
        bool ok = is_prefix_string(queries[i][check % 5], lists[i], 100);
        check = (check * 31 + (ok ? 7 : 3)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

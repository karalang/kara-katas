// Mirror of stars.kara's bench (the ★ arm).
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3170;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

#define N 100000

// writes the characters left into out and returns how many
static int64_t clear_stars(const char *s, int64_t n, char *out) {
    int64_t *stacks[26];
    int64_t tops[26] = {0};
    for (int k = 0; k < 26; k++) stacks[k] = malloc(n * sizeof(int64_t));
    bool *gone = calloc(n, sizeof(bool));
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == '*') {
            gone[i] = true;
            for (int letter = 0; letter < 26; letter++) {
                if (tops[letter] > 0) {
                    gone[stacks[letter][--tops[letter]]] = true;
                    break;
                }
            }
        } else {
            int letter = s[i] - 'a';
            stacks[letter][tops[letter]++] = i;
        }
    }
    int64_t len = 0;
    for (int64_t i = 0; i < n; i++) {
        if (!gone[i]) out[len++] = s[i];
    }
    for (int k = 0; k < 26; k++) free(stacks[k]);
    free(gone);
    return len;
}

int main(void) {
    static char strings[24][N];
    for (int t = 0; t < 24; t++) {
        int64_t letters = 1 + (t * 5) % 26;
        int64_t stars = 2 * t;
        int64_t open = 0;
        for (int i = 0; i < N; i++) {
            if (open > 0 && next_random() % 100 < stars) {
                strings[t][i] = '*';
                open--;
            } else {
                strings[t][i] = (char)('a' + next_random() % letters);
                open++;
            }
        }
    }
    char *out = malloc(N);
    int64_t total = 0, check = 0;
    for (int r = 0; r < 8; r++) {
        for (int t = 0; t < 24; t++) {
            int64_t len = clear_stars(strings[t], N, out);
            total += len;
            for (int64_t i = 0; i < len; i++) check = (check * 31 + (unsigned char)out[i]) % 1000000007;
        }
    }
    free(out);
    printf("24 strings of 100000 characters, 8 rounds: %lld characters left, checksum %lld\n",
           (long long)total, (long long)check);
    return 0;
}

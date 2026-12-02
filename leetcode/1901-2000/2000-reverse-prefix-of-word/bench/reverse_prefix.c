// LeetCode #2000: Reverse Prefix of Word -- bench, the ★ arm in C
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// the answer in a fresh buffer: the word copied, then the letters up to
// the first `ch` swapped from both ends toward the middle
static char *reverse_prefix(const char *word, char ch) {
    size_t n = strlen(word);
    char *letters = malloc(n + 1);
    memcpy(letters, word, n + 1);
    char *at = strchr(letters, ch);
    if (at != NULL) {
        long i = 0, j = at - letters;
        while (i < j) {
            char t = letters[i];
            letters[i] = letters[j];
            letters[j] = t;
            i++;
            j--;
        }
    }
    return letters;
}

static long long seed = 2000;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    char words[10][251];
    for (int t = 0; t < 10; t++) {
        for (int i = 0; i < 250; i++) {
            words[t][i] = alphabet[next_random() % 26];
        }
        words[t][250] = '\0';
    }
    long long check = 0;
    for (int k = 0; k < 1000000; k++) {
        char *got = reverse_prefix(words[check % 10], alphabet[check % 26]);
        check = (check * 31 + got[check % 250]) % 1000000007;
        free(got);
    }
    printf("1000000 calls: checksum %lld\n", check);
    return 0;
}

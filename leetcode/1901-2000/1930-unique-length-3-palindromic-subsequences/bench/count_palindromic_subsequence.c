// LeetCode #1930: Unique Length-3 Palindromic Subsequences -- bench: the ★
// arm over 20 strings of 10^5 letters built once, 150 calls

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define LEN 100000

static int64_t count_palindromic_subsequence(const char *s, int64_t n) {
    int64_t first[26], last[26];
    for (int c = 0; c < 26; c++) first[c] = last[c] = -1;
    for (int64_t i = 0; i < n; i++) {
        int c = s[i] - 'a';
        if (first[c] == -1) first[c] = i;
        last[c] = i;
    }
    int64_t count = 0;
    for (int c = 0; c < 26; c++) {
        if (first[c] != -1 && last[c] - first[c] >= 2) {
            char *middle = calloc(26, 1);
            for (int64_t i = first[c] + 1; i < last[c]; i++) middle[s[i] - 'a'] = 1;
            for (int m = 0; m < 26; m++) count += middle[m];
            free(middle);
        }
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static char texts[20][LEN];

int main(void) {
    int64_t seed = 1930;
    for (int k = 0; k < 20; k++)
        for (int j = 0; j < LEN; j++) texts[k][j] = (char)('a' + next_random(&seed) % 26);
    int64_t check = 0;
    for (int64_t i = 0; i < 150; i++) {
        int64_t got = count_palindromic_subsequence(texts[(check + i) % 20], LEN);
        check = (check * 31 + got + i) % 1000000007;
    }
    printf("150 calls: checksum %lld\n", (long long)check);
    return 0;
}

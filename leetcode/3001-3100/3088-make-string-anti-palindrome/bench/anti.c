// LeetCode #3088 bench -- the ★ arm's mirror: the letters sorted, and
// each place from the middle on that faces its own letter swapped past
// the run; C sorts the letters with qsort.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int by_char(const void *a, const void *b) {
    return (int)*(const unsigned char *)a - (int)*(const unsigned char *)b;
}

// writes the answer into out (n + 1 bytes); returns 0 when there is none
static int make_anti_palindrome(const char *s, long n, char *out) {
    memcpy(out, s, n);
    out[n] = 0;
    qsort(out, n, 1, by_char);
    long m = n / 2, i = m, j = m;
    while (j < n && out[j] == out[m]) j++;
    while (i < n && out[i] == out[n - 1 - i]) {
        if (j >= n) {
            strcpy(out, "-1");
            return 0;
        }
        char x = out[i];
        out[i] = out[j];
        out[j] = x;
        i++;
        j++;
    }
    return 1;
}

static long long seed = 3088;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 50;
    const long size = 200000;
    const char *letters = "abc";
    char **cases = malloc(sizeof(char *) * count);
    for (int c = 0; c < count; c++) {
        cases[c] = malloc(size + 1);
        for (long j = 0; j < size; j++) cases[c][j] = letters[next_random() % 3];
        cases[c][size] = 0;
    }
    char *out = malloc(size + 1);
    long long check = 0;
    for (int c = 0; c < count; c++) {
        make_anti_palindrome(cases[c], size, out);
        for (const unsigned char *p = (const unsigned char *)out; *p; p++)
            check = (check * 131 + *p) % 1000000007;
    }
    printf("%d strings of %ld letters: checksum %lld\n", count, size, check);
    for (int c = 0; c < count; c++) free(cases[c]);
    free(cases);
    free(out);
    return 0;
}

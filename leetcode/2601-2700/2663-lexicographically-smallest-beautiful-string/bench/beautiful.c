// LeetCode #2663: Lexicographically Smallest Beautiful String -- the ★ arm
// in C, benched: the last place that can take a larger fitting letter
// takes the smallest, and every place after it the smallest that fits; the
// same workload as beautiful.kara. Strings are NUL-terminated buffers.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int fits(const int64_t *letters, int64_t i, int64_t c) {
    return (i < 1 || letters[i - 1] != c) && (i < 2 || letters[i - 2] != c);
}

// The answer as a new buffer, empty when there is none.
static char *smallest_beautiful_string(const char *s, int64_t k) {
    int64_t n = (int64_t)strlen(s);
    int64_t *letters = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) letters[i] = s[i] - 'a';
    char *out = malloc(n + 1);
    out[0] = 0;
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t c = letters[i] + 1;
        while (c < k && !fits(letters, i, c)) c++;
        if (c < k) {
            letters[i] = c;
            for (int64_t j = i + 1; j < n; j++) {
                int64_t d = 0;
                while (!fits(letters, j, d)) d++;
                letters[j] = d;
            }
            for (int64_t j = 0; j < n; j++) out[j] = (char)('a' + letters[j]);
            out[n] = 0;
            break;
        }
    }
    free(letters);
    return out;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 100000, k = 4, seed = 2663;
    int64_t *letters = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        int64_t c = next_random(&seed) % k;
        while ((i >= 1 && letters[i - 1] == c) || (i >= 2 && letters[i - 2] == c)) c = next_random(&seed) % k;
        letters[i] = c;
    }
    char *s = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) s[i] = (char)('a' + letters[i]);
    s[n] = 0;
    int64_t *tail = malloc(sizeof(int64_t) * n);
    char *t = malloc(n + 1);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 600; pass++) {
        int64_t p = place(&seed, n - 10) + 10;
        for (int64_t j = 0; j < n; j++) tail[j] = s[j] - 'a';
        for (int64_t j = p; j < n; j++) {
            int64_t c = k - 1;
            while (tail[j - 1] == c || tail[j - 2] == c) c--;
            tail[j] = c;
        }
        for (int64_t j = 0; j < n; j++) t[j] = (char)('a' + tail[j]);
        t[n] = 0;
        char *answer = smallest_beautiful_string(t, k);
        int64_t len = (int64_t)strlen(answer);
        check = (check * 1009 + len + pass) % 1000000007;
        for (int64_t j = 0; j < len; j += 1000) check = (check * 31 + (unsigned char)answer[j]) % 1000000007;
        free(s);
        s = answer;
    }
    printf("600 passes over a string of 100000 letters: checksum %lld\n", (long long)check);
    free(s);
    free(t);
    free(tail);
    free(letters);
    return 0;
}

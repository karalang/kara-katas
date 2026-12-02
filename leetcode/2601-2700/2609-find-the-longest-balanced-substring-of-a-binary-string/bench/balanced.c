// LeetCode #2609: Find the Longest Balanced Substring of a Binary String
// -- the ★ arm in C, benched: the same one pass over the runs (the string
// a NUL-terminated char array, copied from the digits each pass), and the
// same workload as balanced.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t find_the_longest_balanced_substring(const char *s) {
    int64_t zeros = 0, ones = 0, best = 0;
    char previous = ' ';
    for (const char *p = s; *p; p++) {
        if (*p == '0') {
            if (previous == '1') {
                zeros = 0;
                ones = 0;
            }
            zeros++;
        } else {
            ones++;
            int64_t piece = 2 * (zeros < ones ? zeros : ones);
            if (piece > best) best = piece;
        }
        previous = *p;
    }
    return best;
}

static int64_t seed = 2609;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t n = 200000;
    char *digits = malloc(n);
    char *s = malloc(n + 1);
    int64_t len = 0;
    char digit = '0';
    while (len < n) {
        int64_t run = next_random() % 20 + 1;
        for (int64_t r = 0; r < run && len < n; r++) digits[len++] = digit;
        digit = digit == '0' ? '1' : '0';
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 100; pass++) {
        for (int r = 0; r < 10; r++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % n;
            digits[i] = digits[i] == '0' ? '1' : '0';
        }
        memcpy(s, digits, n);
        s[n] = '\0';
        check = (check * 31 + find_the_longest_balanced_substring(s) + pass) % 1000000007;
    }
    printf("100 passes over 200000 digits: checksum %lld\n", (long long)check);
    free(digits);
    free(s);
    return 0;
}

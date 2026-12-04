// LeetCode #3340 -- the bench in C, the ★ arm: one pass over the digits,
// each added when its index is even and taken off when it is odd: the
// string is balanced when the two sums cancel.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define STRINGS 800000
#define DIGITS 100
#define POOL 4000100

static bool is_balanced(const char *num, int n) {
    int64_t difference = 0;
    for (int i = 0; i < n; i++) {
        int64_t digit = num[i] - '0';
        if (i % 2 == 0)
            difference += digit;
        else
            difference -= digit;
    }
    return difference == 0;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 800000 strings of 100 digits, the constraints' most, all cut before
    // any is answered from a run of 4000100 random digits, each string
    // starting 5 digits after the last
    int64_t seed = 3340;
    char *pool = malloc(POOL);
    for (int i = 0; i < POOL; i++) pool[i] = '0' + next_random(&seed) % 10;
    char **strings = malloc(STRINGS * sizeof(char *));
    for (int i = 0; i < STRINGS; i++) {
        strings[i] = malloc(DIGITS + 1);
        memcpy(strings[i], pool + 5 * i, DIGITS);
        strings[i][DIGITS] = 0;
    }
    int64_t balanced = 0, check = 0;
    for (int i = 0; i < STRINGS; i++) {
        bool answer = is_balanced(strings[i], DIGITS);
        if (answer) balanced++;
        check = (check * 31 + (answer ? 1 : 2)) % 1000000007;
    }
    printf("%d strings of 100 digits: %lld balanced, checksum %lld\n", STRINGS, (long long)balanced, (long long)check);
    for (int i = 0; i < STRINGS; i++) free(strings[i]);
    free(strings);
    free(pool);
    return 0;
}

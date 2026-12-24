// LeetCode #1933 bench -- C: the star arm (run-length index scan)
// on 200 rounds of run-structured strings of at least 50000 chars
// from the LCG. Each round's first run is 2 mod 3 (length 2, 5 or 8)
// when a drawn flag is set and 0 mod 3 (3, 6 or 9) otherwise, and
// every later run is 0 mod 3, with digits cycling 0..9 so runs never
// merge -- so the answer is exactly the flag, and the checksum
// varies from round to round.
#include <stdio.h>
#include <stdlib.h>

static int is_decomposable(const char *s, long long n) {
    long long twos = 0;
    long long bad = 0;
    long long i = 0;
    while (i < n) {
        long long j = i + 1;
        while (j < n && s[j] == s[i]) j++;
        long long run = j - i;
        if (run % 3 == 1) bad = 1;
        if (run % 3 == 2) twos++;
        i = j;
    }
    return bad == 0 && twos == 1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static const long long two_mod[3] = {2, 5, 8};
    static const long long zero_mod[3] = {3, 6, 9};
    char *s = malloc(50016);
    if (!s) return 1;
    long long seed = 1933;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        long long flag = next_random(&seed) % 2;
        const long long *first = flag == 1 ? two_mod : zero_mod;
        long long len = 0;
        long long digit = 0;
        long long run = first[next_random(&seed) % 3];
        for (long long k = 0; k < run; k++) s[len++] = (char)('0' + digit);
        digit = (digit + 1) % 10;
        while (len < 50000) {
            run = zero_mod[next_random(&seed) % 3];
            for (long long k = 0; k < run; k++) s[len++] = (char)('0' + digit);
            digit = (digit + 1) % 10;
        }
        long long got = is_decomposable(s, len) ? 1 : 0;
        check = (check * 131 + got) % 1000000007;
    }
    free(s);
    printf("200 rounds of 50000-char strings: checksum %lld\n", check);
    return 0;
}

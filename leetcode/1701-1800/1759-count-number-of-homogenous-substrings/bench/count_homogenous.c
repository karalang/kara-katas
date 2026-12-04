// LeetCode #1759: Count Number of Homogenous Substrings -- the bench in C,
// mirroring count_homogenous.kara: one pass keeping the length of the run
// so far.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007

static int count_homogenous(const char *s, int64_t n) {
    int64_t count = 0, run = 0;
    for (int64_t i = 0; i < n; i++) {
        run = i > 0 && s[i] == s[i - 1] ? run + 1 : 1;
        count = (count + run) % MOD;
    }
    return (int)count;
}

int main(void) {
    int64_t seed = 1759;
    char *strings[1000];
    int64_t lengths[1000];
    for (int j = 0; j < 1000; j++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int64_t n = 1 + (seed / 65536 * 32768 + seed / 65536) % 100000;
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int64_t stay = seed / 65536 % 101;
        char *s = malloc(n + 1);
        char last = 'a';
        for (int64_t i = 0; i < n; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            if (i == 0 || seed / 65536 % 100 >= stay) {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                last = (char)(97 + seed / 65536 % 26);
            }
            s[i] = last;
        }
        s[n] = 0;
        strings[j] = s;
        lengths[j] = n;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 6000; call++) {
        int64_t at = (check + call * 7919) % 1000;
        check = (check * 31 + count_homogenous(strings[at], lengths[at])) % 1000000007;
    }
    printf("6000 calls over 1000 strings: checksum %lld\n", (long long)check);
    for (int j = 0; j < 1000; j++) free(strings[j]);
    return 0;
}

// LeetCode #3456 bench -- C: the star arm (a special
// substring is exactly a maximal run of length k, found by
// one run-length scan over the bytes) on 2000 random strings
// from the LCG: 8000..12000 letters over a/b, k in 14..18 --
// long enough that a run of exactly k is uncommon, so most
// cases scan the whole string. The checksum folds in each
// answer.
#include <stdio.h>
#include <stdlib.h>

static int has_special_substring(const char *s, long long n, long long k) {
    long long run = 1;
    for (long long i = 1; i < n; i++) {
        if (s[i] == s[i - 1]) {
            run++;
        } else {
            if (run == k) return 1;
            run = 1;
        }
    }
    return n > 0 && run == k;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3456;
    long long check = 0;
    char *s = malloc(12000);
    for (int c = 0; c < 2000; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        long long k = 14 + next_random(&seed) % 5;
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('a' + next_random(&seed) % 2);
        }
        check = (check * 131 + has_special_substring(s, n, k)) % 1000000007;
    }
    free(s);
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

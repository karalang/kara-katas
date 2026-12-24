// LeetCode #3407 bench -- C: the star arm (split p at
// its one star, KMP-scan s for the earliest prefix
// occurrence, then KMP-scan the remainder for the suffix)
// on 300 random cases from the LCG: s of 8000..12000
// letters over a..d, pattern parts of 6..9 letters over
// a..d -- long enough that the prefix often never occurs
// and the first scan runs the whole string. The checksum
// folds in each case's answer as 1 or 0.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long kmp_end(const char *h, long long n, long long start,
                         const char *pat, long long m) {
    if (m == 0) {
        return start;
    }
    long long lps[64];
    memset(lps, 0, sizeof(lps));
    long long len = 0;
    long long i = 1;
    while (i < m) {
        if (pat[i] == pat[len]) {
            lps[i] = ++len;
            i++;
        } else if (len > 0) {
            len = lps[len - 1];
        } else {
            i++;
        }
    }
    long long j = 0;
    long long i2 = start;
    while (i2 < n) {
        if (h[i2] == pat[j]) {
            i2++;
            j++;
            if (j == m) {
                return i2;
            }
        } else if (j > 0) {
            j = lps[j - 1];
        } else {
            i2++;
        }
    }
    return -1;
}

static int has_match(const char *s, long long n, const char *p, long long m) {
    long long star = 0;
    while (star < m && p[star] != '*') {
        star++;
    }
    long long end = kmp_end(s, n, 0, p, star);
    if (end == -1) {
        return 0;
    }
    return kmp_end(s, n, end, p + star + 1, m - star - 1) != -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const char *letters = "abcd";
    long long seed = 3407;
    long long check = 0;
    char *s = malloc(12001);
    char p[32];
    for (int q = 0; q < 300; q++) {
        long long n = 8000 + next_random(&seed) % 4001;
        for (long long i = 0; i < n; i++) {
            s[i] = letters[next_random(&seed) % 4];
        }
        long long pre_len = 6 + next_random(&seed) % 4;
        long long m = 0;
        for (long long i = 0; i < pre_len; i++) {
            p[m++] = letters[next_random(&seed) % 4];
        }
        p[m++] = '*';
        long long suf_len = 6 + next_random(&seed) % 4;
        for (long long i = 0; i < suf_len; i++) {
            p[m++] = letters[next_random(&seed) % 4];
        }
        check = (check * 131 + has_match(s, n, p, m)) % 1000000007;
    }
    free(s);
    printf("300 random cases: checksum %lld\n", check);
    return 0;
}

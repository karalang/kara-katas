// LeetCode #3545 bench -- C: the
// star arm (26-slot frequency array,
// nonzero frequencies sorted, smallest
// distinct - k summed) on 30000
// strings of length 1000 generated in
// the loop from the LCG (seed 3545):
// each character advances seed =
// (seed * 1103515245 + 12345) %
// 2147483648 and takes the letter
// (seed / 65536) % 26; case i is asked
// k = 1 + i % 26, so every k from 1 to
// 26 is exercised. Generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_ll(const void *a,
                  const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long min_deletion(const char *s,
                              long long k) {
    long long counts[26] = {0};
    for (const char *p = s; *p; p++)
        counts[*p - 97]++;
    long long freqs[26];
    long long distinct = 0;
    for (long long i = 0; i < 26; i++)
        if (counts[i] > 0)
            freqs[distinct++] = counts[i];
    qsort(freqs, (size_t)distinct,
          sizeof(long long), cmp_ll);
    long long excess = distinct - k;
    if (excess <= 0) return 0;
    long long ans = 0;
    for (long long i = 0; i < excess; i++)
        ans += freqs[i];
    return ans;
}

int main(void) {
    long long seed = 3545;
    long long check = 0;
    static char s[1001];
    for (long long c = 0; c < 30000; c++) {
        for (long long pos = 0; pos < 1000;
             pos++) {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            long long pick = (seed / 65536) % 26;
            s[pos] = (char)(97 + pick);
        }
        s[1000] = '\0';
        long long got =
            min_deletion(s, 1 + c % 26);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    printf("30000 strings: checksum %lld\n",
           check);
    return 0;
}

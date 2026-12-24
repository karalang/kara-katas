/* LeetCode #2559 bench -- C: the star arm (prefix
   sums of vowel-ended words, O(1) per query) on 20
   random cases from the LCG: 1..32768 words of 1..10
   letters each (every other letter drawn as a vowel)
   and as many queries as words, so building the words
   and the prefix array is the work. Words live in a
   fixed buffer where the others allocate a string per
   word. */
#include <stdio.h>
#include <string.h>

static int is_vowel(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static char words[32768][11];
    static long long queries[32768][2];
    static long long prefix[32769];
    const char *vowels = "aeiou";
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    long long seed = 2559;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        for (long long i = 0; i < n; i++) {
            long long len = 1 + next_random(&seed) % 10;
            for (long long j = 0; j < len; j++) {
                if (next_random(&seed) % 2 == 0) {
                    words[i][j] = vowels[next_random(&seed) % 5];
                } else {
                    words[i][j] = letters[next_random(&seed) % 26];
                }
            }
            words[i][len] = '\0';
        }
        for (long long i = 0; i < n; i++) {
            long long a = next_random(&seed) % n;
            long long b = next_random(&seed) % n;
            queries[i][0] = a < b ? a : b;
            queries[i][1] = a < b ? b : a;
        }
        prefix[0] = 0;
        for (long long i = 0; i < n; i++) {
            size_t len = strlen(words[i]);
            long long good = len > 0 && is_vowel(words[i][0])
                && is_vowel(words[i][len - 1]) ? 1 : 0;
            prefix[i + 1] = prefix[i] + good;
        }
        for (long long i = 0; i < n; i++) {
            long long v = prefix[queries[i][1] + 1] - prefix[queries[i][0]];
            check = (check * 131 + v) % 1000000007;
        }
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}

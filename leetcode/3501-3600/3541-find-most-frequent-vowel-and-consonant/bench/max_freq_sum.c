// LeetCode #3541 bench -- C: the star
// arm (one pass into a 26-slot count array,
// then the two class maxima) on 100000
// strings of length 100 generated in the
// loop from the LCG (seed 3541): each
// character advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and
// takes the letter (seed / 65536) % 26.
// Generation is inside the timed region.
// The checksum folds in every answer as
// check = (check * 131 + got) % 1000000007.
#include <stdio.h>

static long long max_freq_sum(const char *s) {
    long long counts[26] = {0};
    for (const char *p = s; *p; p++) {
        counts[*p - 'a'] += 1;
    }
    long long vowel = 0;
    long long consonant = 0;
    for (long long i = 0; i < 26; i++) {
        if (i == 0 || i == 4 || i == 8 || i == 14 || i == 20) {
            if (counts[i] > vowel) {
                vowel = counts[i];
            }
        } else if (counts[i] > consonant) {
            consonant = counts[i];
        }
    }
    return vowel + consonant;
}

int main(void) {
    long long seed = 3541;
    long long check = 0;
    char s[101];
    s[100] = '\0';
    for (long long i = 0; i < 100000; i++) {
        for (long long j = 0; j < 100; j++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            s[j] = (char)('a' + (seed / 65536) % 26);
        }
        check = (check * 131 + max_freq_sum(s)) % 1000000007;
    }
    printf("100000 strings: checksum %lld\n", check);
    return 0;
}

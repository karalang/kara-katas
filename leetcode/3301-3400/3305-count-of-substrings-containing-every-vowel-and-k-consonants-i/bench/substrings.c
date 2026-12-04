// LeetCode #3305 -- the bench, in C, the same as substrings.kara: every
// start, extended one letter at a time, with a count per vowel and of
// consonants; a substring counted when all five vowels are in and the
// consonants are exactly k, and the start given up once they pass k.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t vowel_index(char c) {
    switch (c) {
    case 'a': return 0;
    case 'e': return 1;
    case 'i': return 2;
    case 'o': return 3;
    case 'u': return 4;
    default: return -1;
    }
}

static int64_t count_of_substrings(const char *word, int64_t n, int64_t k) {
    int64_t count = 0;
    for (int64_t start = 0; start < n; start++) {
        int64_t seen[5] = {0, 0, 0, 0, 0};
        int64_t kinds = 0;
        int64_t consonants = 0;
        for (int64_t end = start; end < n; end++) {
            int64_t v = vowel_index(word[end]);
            if (v < 0) {
                consonants++;
                if (consonants > k) {
                    break;
                }
            } else {
                if (seen[v] == 0) {
                    kinds++;
                }
                seen[v]++;
            }
            if (kinds == 5 && consonants == k) {
                count++;
            }
        }
    }
    return count;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 4000 words of 250 letters, the constraints' most, over the vowels
    // and two consonants, each with k from 0 to 19, all drawn before any
    // is answered
    seed = 3305;
    const char *letters = "aeioubc";
    char *words = malloc(4000 * 250);
    int64_t *ks = malloc(4000 * sizeof(int64_t));
    for (int c = 0; c < 4000; c++) {
        for (int i = 0; i < 250; i++) {
            words[c * 250 + i] = letters[next_random() % 7];
        }
        ks[c] = next_random() % 20;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 4000; c++) {
        int64_t count = count_of_substrings(words + c * 250, 250, ks[c]);
        total += count;
        check = (check * 31 + count + 1) % 1000000007;
    }
    printf("4000 words of 250 letters: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(words);
    free(ks);
    return 0;
}

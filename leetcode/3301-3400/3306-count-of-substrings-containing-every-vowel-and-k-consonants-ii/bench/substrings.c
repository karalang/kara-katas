// LeetCode #3306 -- the bench, in C, the same as substrings.kara: exactly
// k consonants as at least k minus at least k + 1, each a sliding window
// whose left edge moves on while it holds every vowel and enough
// consonants, the edge then being the count for that right end.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t vowel_index(char c) {
    switch (c) {
    case 'a':
        return 0;
    case 'e':
        return 1;
    case 'i':
        return 2;
    case 'o':
        return 3;
    case 'u':
        return 4;
    default:
        return -1;
    }
}

static int64_t at_least(const char *letters, int64_t n, int64_t bound) {
    int64_t seen[5] = {0, 0, 0, 0, 0};
    int64_t kinds = 0, consonants = 0, left = 0, count = 0;
    for (int64_t right = 0; right < n; right++) {
        int64_t v = vowel_index(letters[right]);
        if (v < 0) {
            consonants++;
        } else {
            if (seen[v] == 0) {
                kinds++;
            }
            seen[v]++;
        }
        while (kinds == 5 && consonants >= bound) {
            int64_t w = vowel_index(letters[left]);
            if (w < 0) {
                consonants--;
            } else {
                seen[w]--;
                if (seen[w] == 0) {
                    kinds--;
                }
            }
            left++;
        }
        count += left;
    }
    return count;
}

static int64_t count_of_substrings(const char *word, int64_t n, int64_t k) {
    return at_least(word, n, k) - at_least(word, n, k + 1);
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 30 words of 200000 letters, the constraints' most, over the vowels
    // and two consonants, each with k from 0 to 99, all drawn before any
    // is answered
    seed = 3306;
    const char *letters = "aeioubc";
    char *words = malloc(30 * 200000);
    int64_t ks[30];
    for (int c = 0; c < 30; c++) {
        for (int i = 0; i < 200000; i++) {
            words[c * 200000 + i] = letters[next_random() % 7];
        }
        ks[c] = next_random() % 100;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 30; c++) {
        int64_t count = count_of_substrings(words + c * 200000, 200000, ks[c]);
        total += count;
        check = (check * 31 + count + 1) % 1000000007;
    }
    printf("30 words of 200000 letters: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(words);
    return 0;
}

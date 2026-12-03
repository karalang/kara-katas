// LeetCode #3298 -- the bench, in C, the same as contain.kara: counted
// by the end of the window; `short` counts the letters whose copies the
// window still lacks, and once none is short the start is pushed right
// until one is.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t valid_substring_count(const char *word1, int64_t n, const char *word2, int64_t m) {
    int64_t lack[26] = {0};
    for (int64_t i = 0; i < m; i++) {
        lack[word2[i] - 'a']++;
    }
    int64_t short_kinds = 0;
    for (int c = 0; c < 26; c++) {
        if (lack[c] > 0) {
            short_kinds++;
        }
    }
    int64_t start = 0;
    int64_t count = 0;
    for (int64_t end = 0; end < n; end++) {
        int c = word1[end] - 'a';
        lack[c]--;
        if (lack[c] == 0) {
            short_kinds--;
        }
        while (short_kinds == 0) {
            int first = word1[start] - 'a';
            lack[first]++;
            if (lack[first] > 0) {
                short_kinds++;
            }
            start++;
        }
        count += start;
    }
    return count;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char *text_of(int64_t length) {
    char *text = malloc(length + 1);
    for (int64_t i = 0; i < length; i++) {
        text[i] = (char)(97 + next_random() % 5);
    }
    text[length] = 0;
    return text;
}

int main(void) {
    // 10 cases of a word of 1000000 letters, the constraints' most, and a
    // word2 of 1 to 20, both over five letters, all drawn before any is
    // answered
    seed = 3298;
    char *words1[10];
    char *words2[10];
    int64_t lengths[10];
    for (int c = 0; c < 10; c++) {
        words1[c] = text_of(1000000);
        lengths[c] = 1 + next_random() % 20;
        words2[c] = text_of(lengths[c]);
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 10; c++) {
        int64_t count = valid_substring_count(words1[c], 1000000, words2[c], lengths[c]);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    printf("10 cases of 1000000 letters: substring sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int c = 0; c < 10; c++) {
        free(words1[c]);
        free(words2[c]);
    }
    return 0;
}

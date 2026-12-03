// LeetCode #3297 -- the bench, in C, the same as rearranged.kara: for
// each start the window grows until it holds every letter of word2 as
// often; every longer end works too, and the end never moves back.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t valid_substring_count(const char *word1, int64_t n, const char *word2, int64_t m) {
    int64_t need[26] = {0};
    for (int64_t i = 0; i < m; i++) {
        need[word2[i] - 'a']++;
    }
    int64_t missing = m;
    int64_t count = 0;
    int64_t end = 0;
    for (int64_t start = 0; start < n; start++) {
        while (end < n && missing > 0) {
            int c = word1[end] - 'a';
            if (need[c] > 0) {
                missing--;
            }
            need[c]--;
            end++;
        }
        if (missing > 0) {
            break;
        }
        count += n - end + 1;
        int c = word1[start] - 'a';
        need[c]++;
        if (need[c] > 0) {
            missing++;
        }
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
    // 90 cases of a word of 100000 letters, the constraints' most, and a
    // word2 of 1 to 20, both over five letters, all drawn before any is
    // answered
    seed = 3297;
    char *words1[90];
    char *words2[90];
    int64_t lengths[90];
    for (int c = 0; c < 90; c++) {
        words1[c] = text_of(100000);
        lengths[c] = 1 + next_random() % 20;
        words2[c] = text_of(lengths[c]);
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 90; c++) {
        int64_t count = valid_substring_count(words1[c], 100000, words2[c], lengths[c]);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    printf("90 cases of 100000 letters: substring sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int c = 0; c < 90; c++) {
        free(words1[c]);
        free(words2[c]);
    }
    return 0;
}

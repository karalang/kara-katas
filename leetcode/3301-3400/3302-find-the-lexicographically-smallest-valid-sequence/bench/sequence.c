// LeetCode #3302 -- the bench, in C, the same as sequence.kara: reach[i]
// is the first index of word2 whose tail word1[i..] holds as a
// subsequence; walking word1, a matching letter is taken, and a
// different one is taken as the one change while the change is unused
// and the rest of word2 fits in what follows.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// writes the sequence to picked and returns its length, 0 for none
static int64_t valid_sequence(const char *a, int64_t n, const char *b, int64_t m, int64_t *picked) {
    int64_t *reach = malloc((n + 1) * sizeof(int64_t));
    reach[n] = m;
    int64_t j = m;
    for (int64_t i = n - 1; i >= 0; i--) {
        if (j > 0 && a[i] == b[j - 1]) {
            j--;
        }
        reach[i] = j;
    }
    int64_t count = 0;
    int changed = 0;
    j = 0;
    for (int64_t i = 0; i < n; i++) {
        if (j == m) {
            break;
        }
        if (a[i] == b[j]) {
            picked[count++] = i;
            j++;
        } else if (!changed && reach[i + 1] <= j + 1) {
            picked[count++] = i;
            changed = 1;
            j++;
        }
    }
    free(reach);
    return j == m ? count : 0;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char *text_of(int64_t length, int64_t letters) {
    char *text = malloc(length + 1);
    for (int64_t i = 0; i < length; i++) {
        text[i] = (char)(97 + next_random() % letters);
    }
    text[length] = 0;
    return text;
}

int main(void) {
    // 30 cases of a word1 of 300000 letters, the constraints' most, over
    // three letters, and a word2 of 100000 drawn the same way, all drawn
    // before any is answered
    seed = 3302;
    char *word1[30];
    char *word2[30];
    for (int c = 0; c < 30; c++) {
        word1[c] = text_of(300000, 3);
        word2[c] = text_of(100000, 3);
    }
    int64_t *picked = malloc(100000 * sizeof(int64_t));
    int64_t total = 0, check = 0;
    for (int c = 0; c < 30; c++) {
        int64_t length = valid_sequence(word1[c], 300000, word2[c], 100000, picked);
        total += length;
        for (int64_t k = 0; k < length; k++) {
            check = (check * 31 + picked[k] + 1) % 1000000007;
        }
    }
    printf("30 cases of 300000 and 100000 letters: length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(picked);
    for (int c = 0; c < 30; c++) {
        free(word1[c]);
        free(word2[c]);
    }
    return 0;
}

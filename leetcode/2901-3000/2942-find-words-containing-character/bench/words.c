// LeetCode #2942 bench -- mirror of words.kara: each word asked whether
// it contains the letter.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define WORDS 50
#define LEN 50

static int64_t find_words_containing(char words[WORDS][LEN + 1], char x, int64_t *found) {
    int64_t count = 0;
    for (int64_t i = 0; i < WORDS; i++)
        if (strchr(words[i], x) != NULL) found[count++] = i;
    return count;
}

static int64_t seed = 2942;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 4000, rounds = 50;
    char (*words)[WORDS][LEN + 1] = malloc(sizeof(*words) * count);
    char *xs = malloc(count);
    for (int c = 0; c < count; c++) {
        for (int w = 0; w < WORDS; w++) {
            for (int j = 0; j < LEN; j++) words[c][w][j] = 'a' + next_random() % 26;
            words[c][w][LEN] = 0;
        }
        xs[c] = 'a' + next_random() % 26;
    }
    int64_t found[WORDS];
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + find_words_containing(words[c], xs[c], found) + round) % 1000000007;
    printf("%d cases of 50 words, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(words);
    free(xs);
    return 0;
}

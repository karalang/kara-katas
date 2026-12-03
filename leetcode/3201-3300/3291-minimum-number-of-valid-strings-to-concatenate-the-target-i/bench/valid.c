// LeetCode #3291 -- the bench, in C, the same as valid.kara: the words in
// a trie, walked along the target from every position the fewest pieces
// reach; every node the walk passes ends a piece.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t min_valid_strings(char **words, int count, const char *target, size_t n) {
    size_t capacity = 26 * 1024, used = 26;
    int64_t *children = malloc(capacity * sizeof(int64_t));
    for (size_t i = 0; i < 26; i++) children[i] = -1;
    for (int w = 0; w < count; w++) {
        size_t node = 0;
        for (const char *c = words[w]; *c; c++) {
            size_t letter = (size_t)(*c - 'a');
            if (children[node * 26 + letter] < 0) {
                if (used + 26 > capacity) {
                    capacity *= 2;
                    children = realloc(children, capacity * sizeof(int64_t));
                }
                children[node * 26 + letter] = (int64_t)(used / 26);
                for (size_t i = 0; i < 26; i++) children[used + i] = -1;
                used += 26;
            }
            node = (size_t)children[node * 26 + letter];
        }
    }
    int64_t none = (int64_t)n + 1;
    int64_t *fewest = malloc((n + 1) * sizeof(int64_t));
    for (size_t i = 0; i <= n; i++) fewest[i] = none;
    fewest[0] = 0;
    for (size_t i = 0; i < n; i++) {
        if (fewest[i] == none) continue;
        int64_t node = 0;
        for (size_t j = i; j < n; j++) {
            node = children[node * 26 + (target[j] - 'a')];
            if (node < 0) break;
            if (fewest[i] + 1 < fewest[j + 1]) fewest[j + 1] = fewest[i] + 1;
        }
    }
    int64_t answer = fewest[n] == none ? -1 : fewest[n];
    free(fewest);
    free(children);
    return answer;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 35 cases of 20 words of 1000 letters, 19 a run of 500 to 999 a's
    // and then a's and b's at random and one a b and then the same, and a
    // target of 5000, the constraints' most, of runs of up to 399 a's each
    // ended by a b, so that the walks run long, all drawn before any is
    // answered
    enum { CASES = 35, WORDS = 20 };
    seed = 3291;
    char *words[CASES][WORDS];
    char *targets[CASES];
    for (int c = 0; c < CASES; c++) {
        for (int w = 0; w < 19; w++) {
            int64_t run = 500 + next_random() % 500;
            char *word = malloc(1001);
            memset(word, 'a', (size_t)run);
            for (int64_t i = run; i < 1000; i++) word[i] = (char)(97 + next_random() % 2);
            word[1000] = 0;
            words[c][w] = word;
        }
        char *last = malloc(1001);
        last[0] = 'b';
        for (int i = 1; i < 1000; i++) last[i] = (char)(97 + next_random() % 2);
        last[1000] = 0;
        words[c][19] = last;
        char *target = malloc(5000 + 401);
        size_t length = 0;
        while (length < 5000) {
            int64_t run = next_random() % 400;
            memset(target + length, 'a', (size_t)run);
            length += (size_t)run;
            target[length++] = 'b';
        }
        target[5000] = 0;
        targets[c] = target;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t pieces = min_valid_strings(words[c], WORDS, targets[c], 5000);
        total += pieces;
        check = (check * 31 + pieces + 1) % 1000000007;
    }
    for (int c = 0; c < CASES; c++) {
        for (int w = 0; w < WORDS; w++) free(words[c][w]);
        free(targets[c]);
    }
    printf("35 cases of 20 words and 5000 letters: piece sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

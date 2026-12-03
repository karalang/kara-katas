// LeetCode #3292 -- the bench, in C, the same as valid.kara: an
// Aho-Corasick automaton over the words gives the longest valid string
// ending at each position of the target, and from the end the longest
// last piece is taken each time.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t min_valid_strings(char **words, int count, const char *target, size_t n) {
    size_t total = 1;
    for (int w = 0; w < count; w++) total += strlen(words[w]);
    int64_t *next = malloc(total * 26 * sizeof(int64_t));
    int64_t *depth = malloc(total * sizeof(int64_t));
    for (size_t i = 0; i < 26; i++) next[i] = -1;
    depth[0] = 0;
    size_t nodes = 1;
    for (int w = 0; w < count; w++) {
        size_t node = 0;
        for (const char *c = words[w]; *c; c++) {
            size_t letter = (size_t)(*c - 'a');
            if (next[node * 26 + letter] < 0) {
                next[node * 26 + letter] = (int64_t)nodes;
                depth[nodes] = depth[node] + 1;
                for (size_t i = 0; i < 26; i++) next[nodes * 26 + i] = -1;
                nodes++;
            }
            node = (size_t)next[node * 26 + letter];
        }
    }
    size_t *link = calloc(nodes, sizeof(size_t));
    size_t *queue = malloc(nodes * sizeof(size_t));
    size_t head = 0, tail = 0;
    for (size_t letter = 0; letter < 26; letter++) {
        if (next[letter] < 0) next[letter] = 0;
        else queue[tail++] = (size_t)next[letter];
    }
    while (head < tail) {
        size_t node = queue[head++];
        for (size_t letter = 0; letter < 26; letter++) {
            int64_t child = next[node * 26 + letter];
            if (child < 0) {
                next[node * 26 + letter] = next[link[node] * 26 + letter];
            } else {
                link[child] = (size_t)next[link[node] * 26 + letter];
                queue[tail++] = (size_t)child;
            }
        }
    }
    int64_t *ending = malloc(n * sizeof(int64_t));
    size_t state = 0;
    for (size_t j = 0; j < n; j++) {
        state = (size_t)next[state * 26 + (size_t)(target[j] - 'a')];
        ending[j] = depth[state];
    }
    int64_t pieces = 0;
    size_t at = n;
    while (at > 0) {
        if (ending[at - 1] == 0) {
            pieces = -1;
            break;
        }
        at -= (size_t)ending[at - 1];
        pieces++;
    }
    free(ending);
    free(queue);
    free(link);
    free(depth);
    free(next);
    return pieces;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 12 cases of 20 words of 5000 letters over a and b, the
    // constraints' most, and a target of 50000 made of prefixes of 100 to
    // 4999 letters of the words, all drawn before any is answered
    enum { CASES = 12, WORDS = 20 };
    seed = 3292;
    char *words[CASES][WORDS];
    char *targets[CASES];
    for (int c = 0; c < CASES; c++) {
        for (int w = 0; w < WORDS; w++) {
            char *word = malloc(5001);
            for (int i = 0; i < 5000; i++) word[i] = (char)(97 + next_random() % 2);
            word[5000] = 0;
            words[c][w] = word;
        }
        char *target = malloc(50000 + 5000);
        size_t length = 0;
        while (length < 50000) {
            const char *word = words[c][next_random() % 20];
            size_t take = (size_t)(100 + next_random() % 4900);
            memcpy(target + length, word, take);
            length += take;
        }
        target[50000] = 0;
        targets[c] = target;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t pieces = min_valid_strings(words[c], WORDS, targets[c], 50000);
        total += pieces;
        check = (check * 31 + pieces + 1) % 1000000007;
    }
    for (int c = 0; c < CASES; c++) {
        for (int w = 0; w < WORDS; w++) free(words[c][w]);
        free(targets[c]);
    }
    printf("12 cases of 20 words and 50000 letters: piece sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

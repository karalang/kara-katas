// LeetCode #2937 bench -- mirror of ops.kara: the longest common prefix
// walked letter by letter.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char s[3][101];
    int64_t len[3];
} Triple;

static int64_t find_minimum_operations(const Triple *t) {
    int64_t shortest = t->len[0];
    if (t->len[1] < shortest) shortest = t->len[1];
    if (t->len[2] < shortest) shortest = t->len[2];
    int64_t common = 0;
    while (common < shortest && t->s[0][common] == t->s[1][common] && t->s[1][common] == t->s[2][common])
        common++;
    if (common == 0) return -1;
    return t->len[0] + t->len[1] + t->len[2] - 3 * common;
}

static int64_t seed = 2937;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 20000, rounds = 100;
    Triple *cases = malloc(sizeof(Triple) * count);
    for (int c = 0; c < count; c++) {
        int64_t lengths[3];
        for (int i = 0; i < 3; i++) lengths[i] = 1 + next_random() % 100;
        int64_t shortest = lengths[0];
        if (lengths[1] < shortest) shortest = lengths[1];
        if (lengths[2] < shortest) shortest = lengths[2];
        int64_t shared = shortest - next_random() % 3;
        if (shared < 0) shared = 0;
        char prefix[101];
        for (int64_t i = 0; i < shared; i++) prefix[i] = next_random() % 2 == 0 ? 'a' : 'b';
        for (int i = 0; i < 3; i++) {
            memcpy(cases[c].s[i], prefix, shared);
            for (int64_t j = shared; j < lengths[i]; j++) cases[c].s[i][j] = next_random() % 2 == 0 ? 'a' : 'b';
            cases[c].s[i][lengths[i]] = 0;
            cases[c].len[i] = lengths[i];
        }
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + find_minimum_operations(&cases[c]) + 1 + round) % 1000000007;
    printf("%d triples, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(cases);
    return 0;
}

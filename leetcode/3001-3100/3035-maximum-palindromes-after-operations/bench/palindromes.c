// LeetCode #3035: Maximum Palindromes After Operations -- the bench twin
// of palindromes.kara: the pairs among all the letters counted once,
// then the words taken shortest first, each needing half its length in
// pairs, while the pairs last.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t max_palindromes_after_operations(char **words, int n) {
    int64_t counts[26] = {0};
    int64_t lengths[128];
    for (int i = 0; i < n; i++) {
        lengths[i] = (int64_t)strlen(words[i]);
        for (const char *p = words[i]; *p; p++)
            counts[*p - 'a']++;
    }
    int64_t pairs = 0;
    for (int c = 0; c < 26; c++)
        pairs += counts[c] / 2;
    qsort(lengths, n, sizeof(int64_t), cmp_i64);
    int64_t answer = 0;
    for (int i = 0; i < n; i++) {
        if (pairs < lengths[i] / 2)
            break;
        pairs -= lengths[i] / 2;
        answer++;
    }
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 1000, SIZE = 100 };
    const int64_t rounds = 50;
    static char *cases[COUNT][SIZE];
    int64_t seed = 3035;
    for (int c = 0; c < COUNT; c++) {
        int64_t letters = (int64_t[]){2, 26}[next_random(&seed) % 2];
        for (int i = 0; i < SIZE; i++) {
            int64_t len = 1 + next_random(&seed) % 100;
            char *w = malloc(len + 1);
            for (int64_t j = 0; j < len; j++)
                w[j] = (char)('a' + next_random(&seed) % letters);
            w[len] = 0;
            cases[c][i] = w;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + max_palindromes_after_operations(cases[c], SIZE) + round) % 1000000007;
    printf("%d lists of %d words, %lld rounds: checksum %lld\n", COUNT, SIZE, (long long)rounds, (long long)check);
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < SIZE; i++)
            free(cases[c][i]);
    return 0;
}

// LeetCode #3029: Minimum Time to Revert Word to Initial State I -- the
// bench twin of revert.kara: the first t whose rest after t * k letters
// is the word's own start, or which leaves nothing. The letters are
// copied out of the string first, as the other twins collect them.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t minimum_time_to_initial_state(const char *word, int64_t k) {
    int64_t n = (int64_t)strlen(word);
    char *letters = malloc(n);
    memcpy(letters, word, n);
    int64_t t = 1;
    while (t * k < n && memcmp(letters + t * k, letters, n - t * k) != 0)
        t++;
    free(letters);
    return t;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 200000, n = 50, rounds = 10;
    int64_t seed = 3029;
    char *words = malloc(count * (n + 1));
    int64_t *ks = malloc(count * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++)
            words[c * (n + 1) + i] = "ab"[next_random(&seed) % 2];
        words[c * (n + 1) + n] = '\0';
        ks[c] = 1 + next_random(&seed) % 5;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + minimum_time_to_initial_state(words + c * (n + 1), ks[c]) + round) % 1000000007;
    printf("%lld words of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(words);
    free(ks);
    return 0;
}

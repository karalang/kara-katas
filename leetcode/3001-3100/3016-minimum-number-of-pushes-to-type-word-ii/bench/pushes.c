// LeetCode #3016: Minimum Number of Pushes to Type Word II -- the bench
// twin of pushes.kara: each letter's count, sorted largest first, the
// i-th costing i / 8 + 1 pushes a time.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int by_largest(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (y > x) - (y < x);
}

static int64_t minimum_pushes(const char *word, int64_t n) {
    int64_t counts[26] = {0};
    for (int64_t i = 0; i < n; i++) counts[word[i] - 'a'] += 1;
    qsort(counts, 26, sizeof(int64_t), by_largest);
    int64_t total = 0;
    for (int64_t i = 0; i < 26; i++) total += (i / 8 + 1) * counts[i];
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 100, n = 100000, rounds = 3;
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    int64_t seed = 3016;
    char **words = malloc(count * sizeof(char *));
    for (int64_t c = 0; c < count; c++) {
        words[c] = malloc(n);
        for (int64_t i = 0; i < n; i++) {
            int64_t a = next_random(&seed) % 26;
            int64_t b = next_random(&seed) % 26;
            words[c][i] = alphabet[a < b ? a : b];
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + minimum_pushes(words[c], n) + round) % 1000000007;
    printf("%lld words of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) free(words[c]);
    free(words);
    return 0;
}

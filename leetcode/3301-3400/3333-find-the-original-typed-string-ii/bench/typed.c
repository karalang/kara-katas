// LeetCode #3333 -- the bench in C, the ★ arm: the word cut into runs of
// one letter; the product of the run lengths, less the choices shorter
// than `k`, counted by a table of the letters past one per run, read
// from prefix sums.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define WORDS 36

static int64_t possible_string_count(const char *word, int64_t n, int64_t k) {
    int64_t *runs = malloc(n * sizeof(int64_t));
    int64_t m = 0, length = 1;
    for (int64_t i = 1; i < n; i++) {
        if (word[i] == word[i - 1]) {
            length++;
        } else {
            runs[m++] = length;
            length = 1;
        }
    }
    runs[m++] = length;
    int64_t total = 1;
    for (int64_t i = 0; i < m; i++) total = total * runs[i] % MOD;
    if (m >= k) {
        free(runs);
        return total;
    }
    int64_t room = k - m;
    int64_t *ways = calloc(room, sizeof(int64_t));
    int64_t *prefix = malloc((room + 1) * sizeof(int64_t));
    ways[0] = 1;
    for (int64_t i = 0; i < m; i++) {
        int64_t r = runs[i];
        prefix[0] = 0;
        for (int64_t j = 0; j < room; j++) prefix[j + 1] = (prefix[j] + ways[j]) % MOD;
        for (int64_t j = 0; j < room; j++) {
            int64_t low = j - r + 1 > 0 ? j - r + 1 : 0;
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD;
        }
    }
    int64_t shorter = 0;
    for (int64_t j = 0; j < room; j++) shorter = (shorter + ways[j]) % MOD;
    free(runs);
    free(ways);
    free(prefix);
    return (total - shorter + MOD) % MOD;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static char *random_runs(int64_t *seed, int64_t runs, int64_t longest, int64_t *n) {
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    char *word = malloc(runs * longest + 1);
    int64_t len = 0, last = 0;
    for (int64_t i = 0; i < runs; i++) {
        int64_t at = (last + 1 + next_random(seed) % 25) % 26;
        int64_t count = 1 + next_random(seed) % longest;
        memset(word + len, letters[at], count);
        len += count;
        last = at;
    }
    word[len] = 0;
    *n = len;
    return word;
}

int main(void) {
    // 36 words of up to 500000 letters, the constraints' most, with `k`
    // 2000, the most, all drawn before any is answered: 20 to 1999 runs,
    // each of 1 to 500000 / runs letters
    int64_t seed = 3333;
    char *words[WORDS];
    int64_t lengths[WORDS];
    for (int w = 0; w < WORDS; w++) {
        int64_t runs = 20 + next_random(&seed) % 1980;
        words[w] = random_runs(&seed, runs, 500000 / runs, &lengths[w]);
    }
    int64_t total = 0, check = 0;
    for (int w = 0; w < WORDS; w++) {
        int64_t count = possible_string_count(words[w], lengths[w], 2000);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    printf("%d words of up to 500000 letters: sum %lld, checksum %lld\n", WORDS, (long long)total, (long long)check);
    for (int w = 0; w < WORDS; w++) free(words[w]);
    return 0;
}

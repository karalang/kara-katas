// LeetCode #3295 -- the bench, in C, the same as spam.kara: the banned
// words in a set, and the message words counted against it, stopping at
// the second match. The set is open addressing over pointers to the
// words, hashed with FNV-1a.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv(const char *s) {
    uint64_t h = 1469598103934665603ULL;
    for (; *s; s++) {
        h ^= (unsigned char)*s;
        h *= 1099511628211ULL;
    }
    return h;
}

static int report_spam(char **message, size_t m, char **banned_words, size_t b) {
    size_t size = 1;
    while (size < 2 * b) size <<= 1;
    const char **table = calloc(size, sizeof(char *));
    for (size_t i = 0; i < b; i++) {
        size_t at = fnv(banned_words[i]) & (size - 1);
        while (table[at] && strcmp(table[at], banned_words[i]) != 0) at = (at + 1) & (size - 1);
        table[at] = banned_words[i];
    }
    int matches = 0, spam = 0;
    for (size_t i = 0; i < m && !spam; i++) {
        size_t at = fnv(message[i]) & (size - 1);
        while (table[at]) {
            if (strcmp(table[at], message[i]) == 0) {
                if (++matches == 2) spam = 1;
                break;
            }
            at = (at + 1) & (size - 1);
        }
    }
    free(table);
    return spam;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char *word_of(int64_t low, int64_t high, int64_t letters) {
    int64_t length = low + next_random() % (high - low + 1);
    char *word = malloc((size_t)length + 1);
    for (int64_t i = 0; i < length; i++) word[i] = (char)(97 + next_random() % letters);
    word[length] = 0;
    return word;
}

int main(void) {
    // 28 cases of 100000 message words and 100000 banned words, the
    // constraints' most, the message picked from the first half of a pool
    // of 50000 words of 6 to 15 letters and the banned words from the
    // second, then 0, 1 or 2 banned words copied into the message, all
    // drawn before any is answered; each asked both ways round, in 2
    // rounds
    enum { CASES = 28, N = 100000, POOL = 50000 };
    seed = 3295;
    char **pool = malloc(POOL * sizeof(char *));
    for (int i = 0; i < POOL; i++) pool[i] = word_of(6, 15, 26);
    char **messages = malloc((size_t)CASES * N * sizeof(char *));
    char **banned = malloc((size_t)CASES * N * sizeof(char *));
    for (size_t c = 0; c < CASES; c++) {
        char **message = messages + c * N, **ban = banned + c * N;
        for (size_t i = 0; i < N; i++) message[i] = pool[next_random() % 25000];
        for (size_t i = 0; i < N; i++) ban[i] = pool[25000 + next_random() % 25000];
        int64_t copies = next_random() % 3;
        for (int64_t k = 0; k < copies; k++) {
            int64_t high = next_random();
            int64_t low = next_random();
            size_t at = (size_t)((high * 32768 + low) % 100000);
            message[at] = ban[next_random() % 100000];
        }
    }
    int64_t spam = 0, check = 0;
    for (int round = 0; round < 2; round++) {
        for (size_t c = 0; c < CASES; c++) {
            int verdicts[2] = {report_spam(messages + c * N, N, banned + c * N, N),
                               report_spam(banned + c * N, N, messages + c * N, N)};
            for (int k = 0; k < 2; k++) {
                spam += verdicts[k];
                check = (check * 31 + verdicts[k] + 1) % 1000000007;
            }
        }
    }
    for (int i = 0; i < POOL; i++) free(pool[i]);
    free(pool);
    free(messages);
    free(banned);
    printf("28 cases of 100000 words, both ways, 2 rounds: %lld spam, checksum %lld\n", (long long)spam, (long long)check);
    return 0;
}

// LeetCode #2904: Shortest and Lexicographically Smallest Beautiful
// String -- the bench's C mirror (see beautiful.kara). Each span is
// copied into a fresh allocation, as `to_string` copies it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 2904;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

// the answer's length; the answer itself is built and freed, as the
// other languages build it
static size_t shortest_beautiful_substring(const char *s, size_t n, size_t k) {
    size_t ones[128], m = 0;
    for (size_t i = 0; i < n; i++)
        if (s[i] == '1') ones[m++] = i;
    char *best = NULL;
    size_t best_len = 0;
    for (size_t i = 0; i + k <= m; i++) {
        size_t len = ones[i + k - 1] + 1 - ones[i];
        char *span = malloc(len + 1);
        memcpy(span, s + ones[i], len);
        span[len] = 0;
        if (best == NULL || len < best_len || (len == best_len && strcmp(span, best) < 0)) {
            free(best);
            best = span;
            best_len = len;
        } else {
            free(span);
        }
    }
    free(best);
    return best_len;
}

int main(void) {
    enum { COUNT = 100000, ROUNDS = 10, N = 100 };
    char (*strs)[N + 1] = malloc(sizeof(char[COUNT][N + 1]));
    size_t *ks = malloc(sizeof(size_t) * COUNT);
    for (int c = 0; c < COUNT; c++) {
        int64_t chance = next_random() % 100 + 1;
        for (int i = 0; i < N; i++) strs[c][i] = next_random() % 100 < chance ? '1' : '0';
        strs[c][N] = 0;
        ks[c] = (size_t)(next_random() % 20 + 1);
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            size_t len = shortest_beautiful_substring(strs[c], N, ks[c]);
            total += (int64_t)len;
            check = (check * 31 + (int64_t)len + round) % 1000000007;
        }
    printf("%d strings of %d, %d rounds: lengths total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    free(strs);
    free(ks);
    return 0;
}

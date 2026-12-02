// LeetCode #2955: Number of Same-End Substrings -- C mirror of same.kara
// (★): prefix counts of every letter, and c * (c + 1) / 2 same-end
// substrings for a letter seen c times in the range.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { COUNT = 10, ROUNDS = 2, N = 30000 };

static void same_end_substring_count(const char *s, int64_t n, const int64_t (*queries)[2], int64_t q, int64_t *out) {
    int64_t (*before)[26] = malloc((size_t)(n + 1) * sizeof *before);
    memset(before[0], 0, sizeof before[0]);
    for (int64_t p = 0; p < n; p++) {
        memcpy(before[p + 1], before[p], sizeof before[0]);
        before[p + 1][s[p] - 'a']++;
    }
    for (int64_t k = 0; k < q; k++) {
        int64_t count = 0;
        for (int c = 0; c < 26; c++) {
            int64_t seen = before[queries[k][1] + 1][c] - before[queries[k][0]][c];
            count += seen * (seen + 1) / 2;
        }
        out[k] = count;
    }
    free(before);
}

static int64_t seed = 2955;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    char *texts = malloc((size_t)COUNT * N);
    int64_t (*queries)[2] = malloc((size_t)COUNT * N * sizeof *queries);
    for (int c = 0; c < COUNT; c++) {
        for (int p = 0; p < N; p++) texts[(size_t)c * N + p] = "abcdefghijklmnopqrstuvwxyz"[next_random() % 26];
        for (int k = 0; k < N; k++) {
            int64_t a = next_random() % N;
            int64_t b = next_random() % N;
            queries[(size_t)c * N + k][0] = a < b ? a : b;
            queries[(size_t)c * N + k][1] = a < b ? b : a;
        }
    }
    int64_t *out = malloc(N * sizeof *out);
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            same_end_substring_count(texts + (size_t)c * N, N, queries + (size_t)c * N, N, out);
            for (int k = 0; k < N; k++) check = (check * 31 + out[k] + round) % 1000000007;
        }
    }
    printf("%d texts of %d letters and queries, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(out);
    free(queries);
    free(texts);
    return 0;
}

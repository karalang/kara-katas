// LeetCode #2953: Count Complete Substrings -- C mirror of complete.kara
// (★): the word cut into runs of near neighbours, then a window of m * k
// letters slid along each run for every m, with a tally of the letters
// at exactly k.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { COUNT = 400, ROUNDS = 3, N = 10000 };

static int64_t count_complete_substrings(const char *s, int64_t n, int64_t k) {
    int64_t total = 0, start = 0;
    while (start < n) {
        int64_t end = start + 1;
        while (end < n && llabs((int64_t)s[end] - (int64_t)s[end - 1]) <= 2) end++;
        for (int64_t m = 1; m < 27; m++) {
            int64_t size = m * k;
            if (size > end - start) break;
            int64_t counts[26] = {0};
            int64_t exact = 0;
            for (int64_t p = start; p < end; p++) {
                int64_t c = s[p] - 'a';
                counts[c]++;
                if (counts[c] == k) exact++;
                else if (counts[c] == k + 1) exact--;
                if (p - start >= size) {
                    int64_t d = s[p - size] - 'a';
                    if (counts[d] == k) exact--;
                    else if (counts[d] == k + 1) exact++;
                    counts[d]--;
                }
                if (p - start + 1 >= size && exact == m) total++;
            }
        }
        start = end;
    }
    return total;
}

static int64_t seed = 2953;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    char *words = malloc((size_t)COUNT * N);
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        for (int p = 0; p < N; p++) words[(size_t)c * N + p] = "abcde"[next_random() % 5];
        ks[c] = 1 + next_random() % 4;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + count_complete_substrings(words + (size_t)c * N, N, ks[c]) + round) % 1000000007;
        }
    }
    printf("%d words of 10000 letters, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(words);
    return 0;
}

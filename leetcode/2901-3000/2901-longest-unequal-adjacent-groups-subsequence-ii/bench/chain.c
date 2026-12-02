// LeetCode #2901: Longest Unequal Adjacent Groups Subsequence II -- the
// bench's C mirror (see chain.kara). Words are NUL-terminated strings of
// at most 5 letters; the answer is an array of copies.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 2901;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int one_apart(const char *a, size_t la, const char *b, size_t lb) {
    if (la != lb) return 0;
    int diff = 0;
    for (size_t k = 0; k < la; k++) diff += a[k] != b[k];
    return diff == 1;
}

// the chosen words, copied, into out; returns how many
static size_t longest_chain(char **words, const size_t *lens, const int64_t *groups, size_t n, char **out, int64_t *longest) {
#define FOLLOWS(i, j) (groups[i] != groups[j] && one_apart(words[i], lens[i], words[j], lens[j]))
    for (size_t i = 0; i < n; i++) longest[i] = 1;
    for (size_t i = n; i-- > 0;)
        for (size_t j = i + 1; j < n; j++)
            if (longest[j] + 1 > longest[i] && FOLLOWS(i, j)) longest[i] = longest[j] + 1;
    size_t at = 0;
    for (size_t i = 1; i < n; i++)
        if (longest[i] > longest[at]) at = i;
    size_t m = 0;
    out[m++] = strdup(words[at]);
    while (longest[at] > 1) {
        size_t next = at + 1;
        while (!(longest[next] == longest[at] - 1 && FOLLOWS(at, next))) next++;
        at = next;
        out[m++] = strdup(words[at]);
    }
    return m;
#undef FOLLOWS
}

int main(void) {
    enum { COUNT = 10, ROUNDS = 10, N = 1000 };
    const char *letters = "abcd";
    static char *words[COUNT][N];
    static size_t lens[COUNT][N];
    static int64_t groups[COUNT][N];
    for (int c = 0; c < COUNT; c++) {
        char seen[3125] = {0};
        size_t have = 0;
        while (have < N) {
            int size = 4 + (int)(next_random() % 2);
            char word[6];
            int code = 0;
            for (int s = 0; s < size; s++) {
                int k = (int)(next_random() % 4);
                word[s] = letters[k];
                code = code * 5 + k + 1;
            }
            word[size] = 0;
            if (!seen[code]) {
                seen[code] = 1;
                words[c][have] = strdup(word);
                lens[c][have] = (size_t)size;
                have++;
            }
        }
        for (int i = 0; i < N; i++) groups[c][i] = next_random() % 4 + 1;
    }
    static char *out[N];
    static int64_t longest[N];
    int64_t total = 0, check = 0;
    for (int r = 0; r < ROUNDS; r++) {
        for (int c = 0; c < COUNT; c++) {
            size_t m = longest_chain(words[c], lens[c], groups[c], N, out, longest);
            total += (int64_t)m;
            check = (check * 31 + (int64_t)m + r) % 1000000007;
            for (size_t k = 0; k < m; k++) {
                check = (check * 31 + (unsigned char)out[k][strlen(out[k]) - 1]) % 1000000007;
                free(out[k]);
            }
        }
    }
    printf("%d cases of %d, %d rounds: %lld words chosen, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) free(words[c][i]);
    return 0;
}

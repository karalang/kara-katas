// LeetCode #3144 -- the ★ arm in C: the fewest pieces for each prefix,
// the last piece grown leftwards with its counts, largest count and
// distinct letters kept; it is balanced exactly when the largest count
// times the distinct letters is its length.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define N 1000

static int64_t minimum_substrings_in_partition(const char *s, int n) {
    int64_t fewest[N + 1];
    for (int i = 0; i <= n; i++) fewest[i] = n;
    fewest[0] = 0;
    for (int end = 1; end <= n; end++) {
        int64_t counts[26];
        memset(counts, 0, sizeof counts);
        int64_t largest = 0, distinct = 0;
        int start = end;
        while (start > 0) {
            start--;
            int letter = s[start] - 'a';
            if (counts[letter] == 0) distinct++;
            counts[letter]++;
            if (counts[letter] > largest) largest = counts[letter];
            if (largest * distinct == end - start && fewest[start] + 1 < fewest[end])
                fewest[end] = fewest[start] + 1;
        }
    }
    return fewest[n];
}

static int64_t seed = 3144;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static char texts[10][N];
    for (int k = 0; k < 10; k++)
        for (int i = 0; i < N; i++) texts[k][i] = (char)('a' + next_random() % (k + 1));
    int64_t check = 0;
    for (int r = 0; r < 5; r++)
        for (int k = 0; k < 10; k++)
            check = (check * 31 + minimum_substrings_in_partition(texts[k], N)) % 1000000007;
    printf("10 strings of 1000 letters, 5 rounds: checksum %lld\n", (long long)check);
    return 0;
}

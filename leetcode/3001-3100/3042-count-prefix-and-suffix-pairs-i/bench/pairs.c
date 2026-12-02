// LeetCode #3042: Count Prefix and Suffix Pairs I -- the bench twin of
// pairs.kara: every pair i < j tried, counted when words[i] both starts
// and ends words[j].
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { COUNT = 4000, SIZE = 50 };
static char words[COUNT][SIZE][11];
static int lens[COUNT][SIZE];

static int64_t count_prefix_suffix_pairs(char (*w)[11], const int *len, int n) {
    int64_t count = 0;
    for (int j = 0; j < n; j++)
        for (int i = 0; i < j; i++)
            if (len[i] <= len[j] && memcmp(w[j], w[i], len[i]) == 0 && memcmp(w[j] + len[j] - len[i], w[i], len[i]) == 0)
                count++;
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t rounds = 25;
    int64_t seed = 3042;
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < SIZE; i++) {
            int len = 1 + (int)(next_random(&seed) % 10);
            for (int k = 0; k < len; k++)
                words[c][i][k] = next_random(&seed) % 4 == 0 ? 'b' : 'a';
            words[c][i][len] = 0;
            lens[c][i] = len;
        }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + count_prefix_suffix_pairs(words[c], lens[c], SIZE) + round) % 1000000007;
    printf("%d lists of %d words, %lld rounds: checksum %lld\n", COUNT, SIZE, (long long)rounds, (long long)check);
    return 0;
}

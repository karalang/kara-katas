// LeetCode #3039: Apply Operations to Make String Empty -- the bench
// twin of empty.kara: the counts found in one pass, then a second pass
// keeps each letter of the largest count at its last place, in order.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int last_non_empty_string(const char *s, int64_t n, char *answer) {
    int64_t count[26] = {0}, last[26] = {0};
    for (int64_t i = 0; i < n; i++) {
        count[s[i] - 'a']++;
        last[s[i] - 'a'] = i;
    }
    int64_t most = 0;
    for (int k = 0; k < 26; k++)
        if (count[k] > most)
            most = count[k];
    int len = 0;
    for (int64_t i = 0; i < n; i++) {
        int k = s[i] - 'a';
        if (count[k] == most && last[k] == i)
            answer[len++] = s[i];
    }
    return len;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    enum { COUNT = 10, SIZE = 500000 };
    const int64_t rounds = 12;
    char *cases = malloc((size_t)COUNT * SIZE);
    int64_t seed = 3039;
    for (int64_t i = 0; i < (int64_t)COUNT * SIZE; i++)
        cases[i] = (char)('a' + next_random(&seed) % 26);
    char answer[26];
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int c = 0; c < COUNT; c++) {
            int len = last_non_empty_string(cases + (size_t)c * SIZE, SIZE, answer);
            for (int j = 0; j < len; j++)
                check = (check * 31 + (unsigned char)answer[j]) % 1000000007;
            check = (check * 31 + len + round) % 1000000007;
        }
    printf("%d strings of %d letters, %lld rounds: checksum %lld\n", COUNT, SIZE, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}

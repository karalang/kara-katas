#include <stdio.h>
#include <stdint.h>
#include <string.h>

static int are_occurrences_equal(const char *s, int64_t n) {
    int64_t counts[26];
    memset(counts, 0, sizeof counts);
    for (int64_t i = 0; i < n; i++) counts[s[i] - 'a']++;
    int64_t seen = 0;
    for (int c = 0; c < 26; c++) {
        if (counts[c] == 0) continue;
        if (seen != 0 && counts[c] != seen) return 0;
        seen = counts[c];
    }
    return 1;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1941;
    static char strings[10][1001];
    int64_t lens[10];
    for (int i = 0; i < 5; i++) {
        int64_t k = 2 + 5 * i, n = 0;
        char chars[1000];
        for (int64_t m = 0; m < 1000 / k; m++)
            for (int64_t c = 0; c < k; c++) chars[n++] = (char)('a' + c);
        for (int64_t j = n - 1; j >= 1; j--) {
            int64_t r = next_random(&seed) % (j + 1);
            char t = chars[j]; chars[j] = chars[r]; chars[r] = t;
        }
        memcpy(strings[2 * i], chars, n);
        lens[2 * i] = n;
        chars[0] = chars[0] == 'a' ? 'b' : 'a';
        memcpy(strings[2 * i + 1], chars, n);
        lens[2 * i + 1] = n;
    }
    int64_t check = 0;
    for (int i = 0; i < 100000; i++) {
        int got = are_occurrences_equal(strings[check % 10], lens[check % 10]);
        check = (check * 31 + (got ? 2 : 1)) % 1000000007;
    }
    printf("100000 calls: checksum %lld\n", (long long)check);
    return 0;
}

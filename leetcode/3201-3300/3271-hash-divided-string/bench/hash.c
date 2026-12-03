// LeetCode #3271 -- the bench, in C, the same as hash.kara: over the
// bytes, block by block, each block's letters summed by their place in
// the alphabet, mod 26, and that place's letter appended to a fresh
// string.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 200
#define LEN 1000

static char *string_hash(const char *s, int64_t n, int64_t k) {
    char *result = malloc(n / k + 1);
    int64_t out = 0;
    for (int64_t start = 0; start < n; start += k) {
        int64_t sum = 0;
        for (int64_t i = start; i < start + k; i++) sum += s[i] - 'a';
        result[out++] = (char)('a' + sum % 26);
    }
    result[out] = 0;
    return result;
}

static int64_t seed = 3271;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 200 random strings of 1000 letters, the constraints' most, each
    // hashed with every block length that divides 1000, 16 rounds, all
    // drawn before any is answered
    char *strings[COUNT];
    for (int c = 0; c < COUNT; c++) {
        strings[c] = malloc(LEN + 1);
        for (int i = 0; i < LEN; i++) strings[c][i] = (char)('a' + next_random() % 26);
        strings[c][LEN] = 0;
    }
    int64_t divisors[LEN];
    int count = 0;
    for (int64_t k = 1; k <= LEN; k++)
        if (LEN % k == 0) divisors[count++] = k;
    int64_t total = 0, check = 0;
    for (int round = 0; round < 16; round++)
        for (int c = 0; c < COUNT; c++)
            for (int d = 0; d < count; d++) {
                char *h = string_hash(strings[c], LEN, divisors[d]);
                int64_t h_fold = 0, len = 0;
                for (; h[len]; len++) h_fold = (h_fold * 31 + h[len]) % 1000000007;
                total += len;
                check = (check * 31 + h_fold) % 1000000007;
                free(h);
            }
    for (int c = 0; c < COUNT; c++) free(strings[c]);
    printf("200 strings of 1000 letters, 16 block lengths, 16 rounds: hash length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

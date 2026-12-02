// LeetCode #1897: Redistribute Characters to Make All Strings Equal --
// the bench in C: the ★ arm over 20000 calls on 20 lists of 100 words of
// 100 letters, built once, each call's list drawn from the checksum so far.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define WORDS 100
#define LEN 100

static bool make_equal(char words[][LEN + 1], int64_t n) {
    int64_t counts[26] = {0};
    for (int64_t k = 0; k < n; k++)
        for (const char *p = words[k]; *p; p++)
            counts[*p - 'a']++;
    for (int i = 0; i < 26; i++)
        if (counts[i] % n != 0)
            return false;
    return true;
}

static int64_t seed = 1897;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char cases[20][WORDS][LEN + 1];

int main(void) {
    for (int c = 0; c < 20; c++) {
        char base[LEN];
        for (int i = 0; i < LEN; i++)
            base[i] = (char)('a' + next_random() % 26);
        for (int k = 0; k < WORDS; k++) {
            char *w = cases[c][k];
            for (int i = 0; i < LEN; i++)
                w[i] = base[i];
            w[LEN] = 0;
            for (int i = LEN - 1; i >= 1; i--) {
                int64_t j = next_random() % (i + 1);
                char t = w[i];
                w[i] = w[j];
                w[j] = t;
            }
        }
        if (c % 2 == 1) {
            int64_t k = next_random() % WORDS;
            int64_t at = next_random() % LEN;
            cases[c][k][at] = (char)('a' + next_random() % 26);
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 20000; call++) {
        bool ok = make_equal(cases[(check * 7 + call) % 20], WORDS);
        check = (check * 31 + (ok ? 2 : 1)) % 1000000007;
    }
    printf("20000 calls: checksum %lld\n", (long long)check);
    return 0;
}

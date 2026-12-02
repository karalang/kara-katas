// LeetCode #1880: Check if Word Equals Summation of Two Words -- the bench
// in C: the same ★ algorithm and workload as is_sum_equal.kara.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static int64_t seed = 1880;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value(const char *word) {
    int64_t v = 0;
    for (const char *p = word; *p; p++) v = v * 10 + (*p - 'a');
    return v;
}

static int is_sum_equal(const char *a, const char *b, const char *t) {
    return value(a) + value(b) == value(t);
}

int main(void) {
    static char triples[1000][3][12];
    for (int k = 0; k < 1000; k++) {
        for (int w = 0; w < 3; w++) {
            int n = 1 + next_random() % 8;
            for (int i = 0; i < n; i++) triples[k][w][i] = (char)('a' + next_random() % 10);
            triples[k][w][n] = 0;
        }
        if (next_random() % 2 == 0) {
            char digits[16];
            snprintf(digits, sizeof digits, "%lld", (long long)(value(triples[k][0]) + value(triples[k][1])));
            int n = (int)strlen(digits);
            for (int i = 0; i < n; i++) triples[k][2][i] = (char)('a' + (digits[i] - '0'));
            triples[k][2][n] = 0;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 10000000; call++) {
        char (*w)[12] = triples[(check * 7 + call) % 1000];
        int yes = is_sum_equal(w[0], w[1], w[2]);
        check = (check * 31 + (yes ? 2 : 1)) % 1000000007;
    }
    printf("10000000 calls: checksum %lld\n", (long long)check);
    return 0;
}

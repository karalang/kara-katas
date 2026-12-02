// LeetCode #1881: Maximum Value after Insertion -- the bench in C: the same
// ★ algorithm and workload as max_value.kara, the answer built in a new
// buffer.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 1881;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char *max_value(const char *n, size_t len, int64_t x) {
    char digit = (char)('0' + x);
    int negative = n[0] == '-';
    size_t at = negative ? 1 : 0;
    while (at < len) {
        if ((negative && n[at] > digit) || (!negative && n[at] < digit)) break;
        at++;
    }
    char *out = malloc(len + 2);
    memcpy(out, n, at);
    out[at] = digit;
    memcpy(out + at + 1, n + at, len - at);
    out[len + 1] = 0;
    return out;
}

int main(void) {
    static char numbers[200][10002];
    static size_t lens[200];
    for (int k = 0; k < 200; k++) {
        size_t m = 0;
        if (next_random() % 2 == 0) numbers[k][m++] = '-';
        numbers[k][m++] = (char)('1' + next_random() % 9);
        for (int i = 1; i < 10000; i++) numbers[k][m++] = (char)('0' + next_random() % 10);
        numbers[k][m] = 0;
        lens[k] = m;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 10000; call++) {
        int64_t k = (check * 7 + call) % 200;
        char *out = max_value(numbers[k], lens[k], 1 + check % 9);
        int64_t len = (int64_t)lens[k] + 1;
        check = (check * 31 + len + (unsigned char)out[check % len]) % 1000000007;
        free(out);
    }
    printf("10000 calls: checksum %lld\n", (long long)check);
    return 0;
}

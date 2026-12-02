// Mirror of digits.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

// the kept letters written into a fresh buffer, a digit taking the last
static char *clear_digits(const char *s, long long n, long long *len) {
    char *kept = malloc((size_t)n + 1);
    long long top = 0;
    for (long long i = 0; i < n; i++) {
        char c = s[i];
        if (c >= '0' && c <= '9') {
            if (top > 0) top--;
        } else {
            kept[top++] = c;
        }
    }
    kept[top] = '\0';
    *len = top;
    return kept;
}

int main(void) {
    long long seed = 3174;
    enum { T = 30000, N = 100 };
    char *strings = malloc((size_t)T * N);
    for (long long t = 0; t < T; t++) {
        long long letters = 1 + t % 26;
        long long digits = t % 50;
        long long open = 0;
        char *s = strings + t * N;
        for (int i = 0; i < N; i++) {
            if (open > 0 && next_random(&seed) % 100 < digits) {
                s[i] = (char)('0' + next_random(&seed) % 10);
                open--;
            } else {
                s[i] = (char)('a' + next_random(&seed) % letters);
                open++;
            }
        }
    }
    long long total = 0, check = 0;
    for (int r = 0; r < 12; r++) {
        for (long long t = 0; t < T; t++) {
            long long len;
            char *left = clear_digits(strings + t * N, N, &len);
            total += len;
            for (long long i = 0; i < len; i++) {
                check = (check * 31 + (unsigned char)left[i]) % 1000000007;
            }
            free(left);
        }
    }
    printf("30000 strings of 100 characters, 12 rounds: %lld characters, checksum %lld\n", total, check);
    free(strings);
    return 0;
}

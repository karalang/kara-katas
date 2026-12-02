// LeetCode #1957 bench: ten strings of 10^5 letters built once, five of
// all 26 letters in runs of 1 to 6 and five of two letters at random, then
// 1000 calls of the ★ arm, each on the string the checksum so far picks,
// its answer folded by its length and its middle letter.

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define N 100000

// a character is kept unless the last two kept are both the same as it;
// the answer is written to `out`, and its length returned
static int make_fancy_string(const char *s, int n, char *out) {
    int len = 0;
    char last = ' ';
    int run = 0;
    for (int i = 0; i < n; i++) {
        char c = s[i];
        if (c == last) {
            run++;
        } else {
            last = c;
            run = 1;
        }
        if (run <= 2) out[len++] = c;
    }
    return len;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1957;
    char *strings[10];
    for (int k = 0; k < 10; k++) {
        char *s = malloc(N);
        int len = 0;
        while (len < N) {
            if (k % 2 == 0) {
                char c = 'a' + next_random(&seed) % 26;
                int64_t run = 1 + next_random(&seed) % 6;
                for (int64_t r = 0; r < run; r++) {
                    if (len < N) s[len++] = c;
                }
            } else {
                s[len++] = 'a' + next_random(&seed) % 2;
            }
        }
        strings[k] = s;
    }
    int64_t check = 0;
    for (int c = 0; c < 1000; c++) {
        char *out = malloc(N);
        int len = make_fancy_string(strings[check % 10], N, out);
        int64_t mid = out[len / 2];
        check = (check * 31 + (int64_t)len * 131 + mid) % 1000000007;
        free(out);
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 10; k++) free(strings[k]);
    return 0;
}

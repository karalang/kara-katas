// LeetCode #3106 bench -- the ★ arm's mirror: greedy from the left, each
// letter to 'a' when the budget covers its cyclic distance, else pulled
// down by the whole budget.
#include <stdio.h>
#include <stdlib.h>

static void get_smallest_string(const char *s, long n, long long k, char *out) {
    long long left = k;
    for (long i = 0; i < n; i++) {
        long long up = s[i] - 'a';
        long long to_a = up < 26 - up ? up : 26 - up;
        if (to_a <= left) {
            left -= to_a;
            out[i] = 'a';
        } else {
            out[i] = (char)(s[i] - left);
            left = 0;
        }
    }
}

static long long digest(const char *t, long n) {
    long long h = 0;
    for (long i = 0; i < n; i++) h = (h * 131 + (unsigned char)t[i]) % 1000000007;
    return h;
}

static long long seed = 3106;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 12;
    const long size = 400000;
    char *cases = malloc((size_t)count * size);
    for (long j = 0; j < count * size; j++) cases[j] = (char)('a' + next_random() % 26);
    char *out = malloc(size);
    long long check = 0;
    for (int r = 0; r < count; r++) {
        // five budgets, 260000 apart, from 20000 r
        for (int j = 0; j < 5; j++) {
            long long k = 20000LL * r + 260000LL * j;
            get_smallest_string(cases + (long)r * size, size, k, out);
            check = (check * 31 + digest(out, size)) % 1000000007;
        }
    }
    printf("%d strings of %ld letters, 5 budgets each: checksum %lld\n", count, size, check);
    free(out);
    free(cases);
    return 0;
}

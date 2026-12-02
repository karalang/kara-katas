// LeetCode #2982: Find Longest Special Substring That Occurs Thrice II --
// the bench twin of special.kara: each letter's three longest runs
// a >= b >= c give max(a - 2, min(a - 1, b), c).
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define COUNT 20
#define N 500000
#define ROUNDS 5

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }
static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t maximum_length(const char *s, int n) {
    int64_t top[26][3];
    memset(top, 0, sizeof top);
    int i = 0;
    while (i < n) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;
        int c = s[i] - 'a';
        int64_t run = j - i;
        for (int k = 0; k < 3; k++)
            if (run > top[c][k]) {
                int64_t was = top[c][k];
                top[c][k] = run;
                run = was;
            }
        i = j;
    }
    int64_t best = 0;
    for (int c = 0; c < 26; c++) {
        int64_t a = top[c][0], b = top[c][1], d = top[c][2];
        best = max64(max64(max64(best, a - 2), min64(b, a - 1)), d);
    }
    return best > 0 ? best : -1;
}

static int64_t seed = 2982;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char cases[COUNT][N];

int main(void) {
    for (int k = 0; k < COUNT; k++) {
        int64_t c = 0;
        for (int i = 0; i < N; i++) {
            if (i == 0 || next_random() % 10 >= 9) c = next_random() % 3;
            cases[k][i] = 'a' + c;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int k = 0; k < COUNT; k++)
            check = (check * 31 + maximum_length(cases[k], N) + 1 + round) % 1000000007;
    printf("%d strings of %d letters, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}

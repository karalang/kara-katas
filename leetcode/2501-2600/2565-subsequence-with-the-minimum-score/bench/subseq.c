// LeetCode #2565 bench, C: the ★ arm (greedy matches of t from the front
// and the back of s, then one pointer following another) over 600 pairs of
// 3000 and 2000 letters, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define PAIRS 600
#define SLEN 3000
#define TLEN 2000

static int64_t seed = 2565;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char next_letter(char c) { return c == 'a' ? 'b' : c == 'b' ? 'c' : 'a'; }

static int64_t minimum_score(const char *s, int64_t n, const char *t, int64_t m) {
    static int64_t left[TLEN + 1], right[TLEN + 1];
    for (int64_t i = 0; i <= m; i++) {
        left[i] = n + 1;
        right[i] = -1;
    }
    left[0] = 0;
    int64_t p = 0;
    for (int64_t k = 0; k < m; k++) {
        while (p < n && s[p] != t[k]) p++;
        if (p == n) break;
        p++;
        left[k + 1] = p;
    }
    right[m] = n;
    int64_t q = n;
    for (int64_t k = m - 1; k >= 0; k--) {
        while (q > 0 && s[q - 1] != t[k]) q--;
        if (q == 0) break;
        q--;
        right[k] = q;
    }
    int64_t best = m, j = 0;
    for (int64_t i = 0; i <= m; i++) {
        if (left[i] > n) break;
        if (j < i) j = i;
        while (right[j] < left[i]) j++;
        if (j - i < best) best = j - i;
    }
    return best;
}

int main(void) {
    static char ss[PAIRS][SLEN], ts[PAIRS][TLEN];
    for (int k = 0; k < PAIRS; k++) {
        for (int i = 0; i < SLEN; i++) ss[k][i] = "abc"[next_random() % 3];
        for (int i = 0; i < TLEN; i++) ts[k][i] = "abc"[next_random() % 3];
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int k = 0; k < PAIRS; k++) {
            int64_t i = next_random() % SLEN;
            ss[k][i] = next_letter(ss[k][i]);
            int64_t j = next_random() % TLEN;
            ts[k][j] = next_letter(ts[k][j]);
        }
        int64_t start = check % PAIRS;
        for (int64_t i = 0; i < PAIRS; i++) {
            int64_t k = (start + i) % PAIRS;
            int64_t v = minimum_score(ss[k], SLEN, ts[k], TLEN);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    printf("10 passes over 600 pairs of 3000 and 2000 letters: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #2606: Find the Substring With Maximum Cost -- the ★ arm in C,
// benched: the same table and walk, and the same workload as cost.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t maximum_cost_substring(const char *s, int n, const char *chars, int m, const int64_t *vals) {
    int64_t value[26];
    for (int i = 0; i < 26; i++) value[i] = i + 1;
    for (int i = 0; i < m; i++) value[chars[i] - 'a'] = vals[i];
    int64_t best = 0, here = 0;
    for (int i = 0; i < n; i++) {
        here += value[s[i] - 'a'];
        if (here < 0) here = 0;
        if (here > best) best = here;
    }
    return best;
}

static int64_t seed = 2606;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char s[100000];

int main(void) {
    for (int i = 0; i < 100000; i++) s[i] = (char)('a' + next_random() % 26);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 2000; pass++) {
        char chars[26];
        int64_t vals[26];
        int m = 0;
        for (int i = 0; i < 26; i++) {
            if (next_random() % 4 == 0) {
                chars[m] = (char)('a' + i);
                vals[m] = next_random() % 2001 - 1000;
                m++;
            }
        }
        check = (check * 31 + maximum_cost_substring(s, 100000, chars, m, vals) + pass) % 1000000007;
    }
    printf("2000 passes over 100000 letters: checksum %lld\n", (long long)check);
    return 0;
}

// LeetCode #3389 bench -- mirrors good.kara: every letter ends at 0 or at
// a common count t; for each t, the letters walked in order, a letter
// short of t able to take the excess of the letter before it at the
// larger of the two, not their sum.
#include <stdint.h>
#include <stdio.h>

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }
static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t make_string_good(const char *s, int64_t n) {
    int64_t counts[26] = {0};
    for (int64_t k = 0; k < n; k++) counts[s[k] - 'a']++;
    int64_t top = 0;
    for (int i = 0; i < 26; i++) top = max64(top, counts[i]);
    int64_t best = INT64_MAX;
    for (int64_t t = 1; t <= top; t++) {
        int64_t two_back = 0, one_back = 0;
        for (int i = 0; i < 26; i++) {
            int64_t x = counts[i];
            int64_t alone = x >= t ? x - t : min64(x, t - x);
            int64_t here = one_back + alone;
            if (i > 0 && x < t) {
                int64_t p = counts[i - 1];
                int64_t excess = p >= t ? p - t : p;
                here = min64(here, two_back + max64(excess, t - x));
            }
            two_back = one_back;
            one_back = here;
        }
        best = min64(best, one_back);
    }
    return best;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 2 * 10^4 letters, the constraints' most, from the first 4, drawn
    // once; then 200 rounds, the r-th setting one letter anew and
    // answering again
    int64_t seed = 3389;
    enum { N = 20000 };
    static char letters[N + 1];
    for (int64_t k = 0; k < N; k++) letters[k] = (char)('a' + next_random(&seed) % 4);
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 200; r++) {
        letters[r * 7919 % N] = (char)('a' + next_random(&seed) % 4);
        int64_t got = make_string_good(letters, N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("200 rounds over 20000 letters: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}

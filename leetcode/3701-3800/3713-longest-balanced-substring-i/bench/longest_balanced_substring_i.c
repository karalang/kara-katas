/* Bench for LeetCode #3713: the star arm
 * on 120 cases generated in the loop, each a
 * 320-character string over 'a'..'f' from
 * the LCG seeded 3713 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536), continuing across cases.
 * Each case expands from every left edge
 * keeping frequencies, distinct count and
 * maximum frequency; generation is inside
 * the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "120 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 320

static long long longest_balanced(char *s) {
    long long best = 0;
    for (int i = 0; i < N; i++) {
        long long freq[26];
        memset(freq, 0, sizeof(freq));
        long long distinct = 0;
        long long max_freq = 0;
        for (int j = i; j < N; j++) {
            int c = s[j] - 97;
            if (freq[c] == 0) distinct += 1;
            freq[c] += 1;
            if (freq[c] > max_freq)
                max_freq = freq[c];
            long long len = j - i + 1;
            if (max_freq * distinct == len
                    && len > best)
                best = len;
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const char *letters =
        "abcdefghijklmnopqrstuvwxyz";
    long long seed = 3713;
    long long check = 0;
    char s[N + 1];
    s[N] = '\0';
    for (int c = 0; c < 120; c++) {
        for (int t = 0; t < N; t++)
            s[t] = letters[next_random(&seed) % 6];
        check = (check * 131
            + longest_balanced(s))
            % 1000000007LL;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}

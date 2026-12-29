/*
 * Bench for LeetCode #3628: the star
 * arm on 20 queries, each a
 * 100000-character uppercase string
 * (the constraint ceiling) generated in
 * the loop from the LCG seeded 3628 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across queries. Each
 * character is 'A' + draw % 26, one
 * draw per character, so about a
 * twenty-sixth of the string is each of
 * 'L', 'C' and 'T' and the answers run
 * near 10^10, past the checksum
 * modulus. Generation is inside the
 * timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + got
 * % 1000000007) % 1000000007, reducing
 * got first, and prints "20 cases:
 * checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static i64 lct_subsequences(const char *s,
        i64 n) {
    i64 r = 0;
    for (i64 i = 0; i < n; i++) {
        if (s[i] == 'T') {
            r += 1;
        }
    }
    i64 l = 0;
    i64 lc = 0;
    i64 ct = 0;
    i64 lct = 0;
    i64 best_c = 0;
    for (i64 i = 0; i < n; i++) {
        if (l * r > best_c) {
            best_c = l * r;
        }
        if (s[i] == 'L') {
            l += 1;
        } else if (s[i] == 'C') {
            lc += l;
            ct += r;
        } else if (s[i] == 'T') {
            lct += lc;
            r -= 1;
        }
    }
    if (l * r > best_c) {
        best_c = l * r;
    }
    i64 gain = ct;
    if (lc > gain) {
        gain = lc;
    }
    if (best_c > gain) {
        gain = best_c;
    }
    return lct + gain;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    char *s = malloc(100000);
    i64 state = 3628;
    i64 check = 0;
    for (int q = 0; q < 20; q++) {
        for (i64 i = 0; i < 100000; i++) {
            i64 r = next_random(&state);
            s[i] = (char)('A' + r % 26);
        }
        check = (check * 131
            + lct_subsequences(s, 100000)
                % 1000000007LL)
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    free(s);
    return 0;
}

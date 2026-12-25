/*
 * Bench for LeetCode #3614: the
 * star arm on 50 queries, each a
 * string of 100000 operations
 * generated in the loop from the
 * LCG seeded 3614 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state /
 * 65536 -- continuing across
 * queries. Each operation draws
 * once: a '#' every 2000
 * operations while the tracked
 * result length is positive and
 * at most 490000000000000 (so
 * the length doubles 39
 * times and ends near 9 * 10^14,
 * huge but under the 10^15
 * ceiling), otherwise a letter
 * (draw % 10 < 6, the letter
 * (draw / 10) % 26), a '*'
 * (draw % 10 in 6..7) or a '%'
 * (draw % 10 in 8..9), the
 * tracked length updated as the
 * result would be. Then k is
 * four draws folded as
 * k = (k * 32768 + draw) %
 * 1000000000000000. Generation
 * is inside the timed region for
 * every implementation. The sink
 * folds every answer's character
 * code as check = (check * 131 +
 * code) % 1000000007 and prints
 * "50 cases: checksum N".
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

static char process_str_k(const char *cs,
        i64 n, i64 k, i64 *lens) {
    i64 len = 0;
    lens[0] = 0;
    for (i64 i = 0; i < n; i++) {
        char c = cs[i];
        if (c == '*') {
            if (len > 0) {
                len -= 1;
            }
        } else if (c == '#') {
            if (len > 500000000000000000LL) {
                len = 1000000000000000000LL;
            } else {
                len *= 2;
            }
        } else if (c == '%') {
        } else if (len
                < 1000000000000000000LL) {
            len += 1;
        }
        lens[i + 1] = len;
    }
    if (k < 0 || k >= lens[n]) {
        return '.';
    }
    i64 idx = k;
    for (i64 i = n - 1; i >= 0; i--) {
        char c = cs[i];
        i64 prev = lens[i];
        if (c == '*') {
        } else if (c == '#') {
            if (idx >= prev) {
                idx -= prev;
            }
        } else if (c == '%') {
            idx = prev - 1 - idx;
        } else if (idx == prev) {
            return c;
        }
    }
    return '.';
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    char *s = malloc(100000);
    i64 *lens = malloc(
        100001 * sizeof(i64));
    i64 state = 3614;
    i64 check = 0;
    for (int q = 0; q < 50; q++) {
        i64 len = 0;
        for (i64 i = 0; i < 100000; i++) {
            i64 r = next_random(&state);
            if (i % 2000 == 1999 && len > 0
                    && len
                        <= 490000000000000LL) {
                s[i] = '#';
                len *= 2;
            } else if (r % 10 < 6) {
                s[i] = (char)('a'
                    + (r / 10) % 26);
                len += 1;
            } else if (r % 10 < 8) {
                s[i] = '*';
                if (len > 0) {
                    len -= 1;
                }
            } else {
                s[i] = '%';
            }
        }
        i64 k = 0;
        for (int j = 0; j < 4; j++) {
            k = (k * 32768
                + next_random(&state))
                % 1000000000000000LL;
        }
        check = (check * 131
            + process_str_k(s, 100000, k,
                lens))
            % 1000000007LL;
    }
    printf("50 cases: checksum %lld\n",
        (long long)check);
    free(s);
    free(lens);
    return 0;
}

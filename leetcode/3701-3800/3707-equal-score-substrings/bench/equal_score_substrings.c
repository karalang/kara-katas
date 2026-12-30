/*
 * Bench for LeetCode #3707: the star arm on
 * 20000 cases generated in the loop. The LCG
 * seeded 3707 -- state = (state * 1103515245
 * + 12345) % 2147483648, draw = state / 65536
 * -- continues across cases, and each case is
 * a 100-character string (the length ceiling)
 * drawn one character at a time over the full
 * alphabet (draw % 26); generation is inside
 * the timed region for every implementation.
 * Each case sums the total, rejects an odd
 * total, and walks the prefix toward half
 * the total. The sink folds each answer as a
 * bit with fold(check, bit), where
 * fold(check, v) = (check * 131 + v) %
 * 1000000007, and prints "20000 cases:
 * checksum N" (741 of the cases answer true).
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

static int equal_score_substrings(
        const char *s) {
    i64 len = (i64)strlen(s);
    if (len < 2) return 0;
    i64 total = 0;
    for (i64 i = 0; i < len; i++)
        total += s[i] - 96;
    if (total % 2 == 1) return 0;
    i64 target = total / 2;
    i64 prefix = 0;
    for (i64 i = 0; i < len - 1; i++) {
        prefix += s[i] - 96;
        if (prefix == target) return 1;
        if (prefix > target) return 0;
    }
    return 0;
}

int main(void) {
    const char *alpha =
        "abcdefghijklmnopqrstuvwxyz";
    i64 state = 3707;
    i64 check = 0;
    for (i64 c = 0; c < 20000; c++) {
        char s[101];
        for (i64 t = 0; t < 100; t++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            s[t] = alpha[(state / 65536) % 26];
        }
        s[100] = '\0';
        i64 ans = equal_score_substrings(s);
        check = (check * 131 + ans)
            % 1000000007LL;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}

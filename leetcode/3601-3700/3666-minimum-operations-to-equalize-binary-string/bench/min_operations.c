/*
 * Bench for LeetCode #3666: the star
 * arm on 200 cases generated in the
 * loop. Each case is a binary string
 * of n = 20000 characters drawn from
 * the LCG seeded 3666 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536 --
 * continuing across cases. The first
 * draw of a case sets k = 1 + draw %
 * 10; each character is then '0' on
 * an even draw and '1' on an odd one,
 * so about half the string is zeros
 * and the small k makes the answer
 * large when it exists at all: 146 of
 * the 200 cases answer between 1 and
 * 10154 operations and 54 are
 * impossible, scanning the whole
 * i loop to n. Every case counts all
 * 20000 characters before the
 * parity-and-capacity loop, so no
 * case exits early. The work is the
 * zero count and the i loop, on top
 * of the same generation loop every
 * implementation runs. Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * every answer as check = (check *
 * 131 + answer + 2) % 1000000007 and
 * prints "200 cases: checksum N".
 *
 * The C mirror generates into a
 * fixed buffer reused across cases,
 * where the other mirrors allocate
 * their string; the counting and the
 * i loop are the same.
 */

#include <stdio.h>

typedef long long i64;

static i64 min_operations(const char *s, i64 k) {
    i64 n = 0;
    i64 z = 0;
    for (const char *p = s; *p; p++) {
        n += 1;
        if (*p == '0') z += 1;
    }
    if (z == 0) return 0;
    if (k <= 0 || k > n) return -1;
    for (i64 i = 1; i < n + 1; i++) {
        if ((i * k - z) % 2 != 0) continue;
        i64 cap_zero = i % 2 == 1 ? i : i - 1;
        i64 cap_one = i % 2 == 0 ? i : i - 1;
        i64 lo = i * k - (n - z) * cap_one;
        if (lo < z) lo = z;
        i64 hi = z * cap_zero;
        if (hi > i * k) hi = i * k;
        if ((lo - z) % 2 != 0) lo += 1;
        if (lo <= hi) return i;
    }
    return -1;
}

int main(void) {
    static char s[20001];
    i64 state = 3666;
    i64 check = 0;
    for (i64 c = 0; c < 200; c++) {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        i64 k = 1 + (state / 65536) % 10;
        for (i64 j = 0; j < 20000; j++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            s[j] = (state / 65536) % 2 == 0
                ? '0' : '1';
        }
        s[20000] = '\0';
        i64 ans = min_operations(s, k);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    printf("200 cases: checksum %lld\n", check);
    return 0;
}

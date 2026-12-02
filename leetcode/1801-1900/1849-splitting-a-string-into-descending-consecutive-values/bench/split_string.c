// LeetCode #1849: Splitting a String Into Descending Consecutive Values --
// the bench in C: the ★ arm over 5 * 10^5 calls on one list of 10^4
// strings of up to 20 digits, built once, half a run of values from up to
// 32767 down, as many as fit, half 20 digits from 0 to 2, each call's
// string drawn from the checksum so far. Each call is handed a pointer to
// the string, not a copy.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static bool rest_descends(const int64_t *digits, int64_t n, int64_t at, int64_t prev) {
    if (at == n) return true;
    int64_t value = 0;
    for (int64_t end = at; end < n; end++) {
        value = value * 10 + digits[end];
        if (value == prev - 1 && rest_descends(digits, n, end + 1, value)) return true;
        if (value >= prev) return false;
    }
    return false;
}

static bool split_string(const char *s) {
    int64_t n = (int64_t)strlen(s);
    int64_t digits[20];
    for (int64_t i = 0; i < n; i++) digits[i] = s[i] - '0';
    int64_t first = 0;
    for (int64_t end = 0; end < n - 1; end++) {
        first = first * 10 + digits[end];
        if (first >= 10000000000LL) return false;
        if (rest_descends(digits, n, end + 1, first)) return true;
    }
    return false;
}

static int64_t seed = 1849;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char strings[10000][21];

int main(void) {
    for (int i = 0; i < 10000; i++) {
        char *s = strings[i];
        size_t len = 0;
        s[0] = 0;
        if (i % 2 == 0) {
            int64_t value = next_random();
            char piece[24];
            for (;;) {
                if (value < 0) break;
                int k = snprintf(piece, sizeof piece, "%lld", (long long)value);
                if (len + (size_t)k > 20) break;
                memcpy(s + len, piece, (size_t)k + 1);
                len += (size_t)k;
                value -= 1;
            }
        } else {
            for (int j = 0; j < 20; j++) s[j] = (char)('0' + next_random() % 3);
            s[20] = 0;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 500000; call++) {
        bool split = split_string(strings[(check * 7 + call) % 10000]);
        check = (check * 31 + (split ? 2 : 1)) % 1000000007;
    }
    printf("500000 calls: checksum %lld\n", (long long)check);
    return 0;
}

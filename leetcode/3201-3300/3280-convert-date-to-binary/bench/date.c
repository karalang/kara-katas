// LeetCode #3280 -- the bench, in C, the same as date.kara: split the
// date at its dashes, parse each part, write each in binary with no
// leading zeros, and join them with dashes again. C has no binary
// conversion in printf before C23, so the bits are written by hand,
// highest first, into a fresh buffer per part as the other languages
// allocate a string per part.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *binary_of(int64_t x) {
    char tmp[64];
    int n = 0;
    do {
        tmp[n++] = (char)('0' + (x & 1));
        x >>= 1;
    } while (x > 0);
    char *out = malloc(n + 1);
    for (int i = 0; i < n; i++) out[i] = tmp[n - 1 - i];
    out[n] = 0;
    return out;
}

static char *convert_date_to_binary(const char *date) {
    char *parts[3];
    int count = 0;
    const char *start = date;
    for (const char *p = date;; p++) {
        if (*p == '-' || *p == 0) {
            int64_t value = strtoll(start, NULL, 10);
            parts[count++] = binary_of(value);
            if (*p == 0) break;
            start = p + 1;
        }
    }
    size_t total = 0;
    for (int i = 0; i < count; i++) total += strlen(parts[i]) + 1;
    char *out = malloc(total);
    size_t at = 0;
    for (int i = 0; i < count; i++) {
        if (i > 0) out[at++] = '-';
        size_t len = strlen(parts[i]);
        memcpy(out + at, parts[i], len);
        at += len;
        free(parts[i]);
    }
    out[at] = 0;
    return out;
}

static int64_t days_in(int64_t year, int64_t month) {
    if (month == 2) return (year % 4 == 0 && (year % 100 != 0 || year % 400 == 0)) ? 29 : 28;
    if (month == 4 || month == 6 || month == 9 || month == 11) return 30;
    return 31;
}

int main(void) {
    // every valid date from 1900-01-01 to 2100-12-31, the constraints'
    // range, written out before any is converted, then converted 40
    // times over
    static char dates[80000][11];
    int n = 0;
    for (int64_t year = 1900; year < 2101; year++)
        for (int64_t month = 1; month < 13; month++)
            for (int64_t day = 1; day <= days_in(year, month); day++)
                snprintf(dates[n++], 11, "%lld-%02lld-%02lld", (long long)year, (long long)month, (long long)day);
    int64_t length = 0, check = 0;
    for (int round = 0; round < 40; round++) {
        for (int i = 0; i < n; i++) {
            char *answer = convert_date_to_binary(dates[i]);
            int64_t len = (int64_t)strlen(answer);
            length += len;
            check = (check * 131 + (unsigned char)answer[len - 1] + len) % 1000000007;
            free(answer);
        }
    }
    printf("%d dates, 40 rounds: answer length %lld, checksum %lld\n", n, (long long)length, (long long)check);
    return 0;
}

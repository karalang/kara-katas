/*
 * Bench for LeetCode #3646: the star arm's
 * enumeration precomputed once -- all 6986
 * special palindromes of length at most 17,
 * generated from every digit subset of 1..9
 * with at most one odd digit, sorted and
 * deduped -- then 800000 queries answered by
 * binary search for the first special strictly
 * greater than n. Queries come from the LCG
 * seeded 3646 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state / 65536):
 * four draws combine base-32768 into a value
 * below 2^60, reduced modulo 10^15 + 1, so n
 * ranges over the full constraint interval
 * 0..10^15. Generation is inside the timed
 * region for every implementation. The sink
 * folds every answer as check = (check * 131
 * + ans % 1000000007) % 1000000007 and prints
 * "800000 cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef int64_t i64;

#define MAX_SPECIALS 10000

static i64 specials[MAX_SPECIALS];
static i64 specials_len = 0;

static i64 build_palindrome(i64 half_value,
        i64 half_len, i64 middle) {
    i64 rev = 0;
    i64 t = half_value;
    while (t > 0) {
        rev = rev * 10 + t % 10;
        t /= 10;
    }
    i64 value = half_value;
    if (middle > 0) {
        value = value * 10 + middle;
    }
    i64 scale = 1;
    for (i64 i = 0; i < half_len; i++) {
        scale *= 10;
    }
    return value * scale + rev;
}

static void generate_half(i64 *quotas, i64 pos,
        i64 half_len, i64 half_value,
        i64 middle) {
    if (pos == half_len) {
        specials[specials_len++] =
            build_palindrome(half_value,
                half_len, middle);
        return;
    }
    for (i64 d = 1; d < 10; d++) {
        if (quotas[d] > 0) {
            quotas[d] -= 1;
            generate_half(quotas, pos + 1,
                half_len, half_value * 10 + d,
                middle);
            quotas[d] += 1;
        }
    }
}

static void subsets(i64 digit, i64 sum,
        i64 odd_count, i64 middle,
        i64 *quotas) {
    if (digit == 10) {
        if (sum >= 1 && odd_count <= 1) {
            generate_half(quotas, 0, sum / 2,
                0, middle);
        }
        return;
    }
    subsets(digit + 1, sum, odd_count, middle,
        quotas);
    if (sum + digit <= 17
            && (digit % 2 == 0
                || odd_count == 0)) {
        quotas[digit] = digit / 2;
        i64 next_middle = middle;
        if (digit % 2 == 1) {
            next_middle = digit;
        }
        subsets(digit + 1, sum + digit,
            odd_count + digit % 2, next_middle,
            quotas);
        quotas[digit] = 0;
    }
}

static int compare_i64(const void *a,
        const void *b) {
    i64 x = *(const i64 *)a;
    i64 y = *(const i64 *)b;
    if (x < y) {
        return -1;
    }
    if (x > y) {
        return 1;
    }
    return 0;
}

static void all_special(void) {
    i64 quotas[10] = {0};
    subsets(1, 0, 0, 0, quotas);
    qsort(specials, (size_t)specials_len,
        sizeof(i64), compare_i64);
    i64 dedup_len = 0;
    for (i64 i = 0; i < specials_len; i++) {
        if (dedup_len == 0
                || specials[i]
                    != specials[dedup_len - 1]) {
            specials[dedup_len++] = specials[i];
        }
    }
    specials_len = dedup_len;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245LL + 12345)
        % 2147483648LL;
    return *state / 65536;
}

int main(void) {
    all_special();
    i64 state = 3646;
    i64 check = 0;
    for (int q = 0; q < 800000; q++) {
        i64 value = 0;
        for (int i = 0; i < 4; i++) {
            value = value * 32768
                + next_random(&state);
        }
        i64 n = value % 1000000000000001LL;
        i64 lo = 0;
        i64 hi = specials_len;
        while (lo < hi) {
            i64 mid = (lo + hi) / 2;
            if (specials[mid] <= n) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        i64 ans = specials[lo];
        check = (check * 131
                + ans % 1000000007LL)
            % 1000000007LL;
    }
    printf("800000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}

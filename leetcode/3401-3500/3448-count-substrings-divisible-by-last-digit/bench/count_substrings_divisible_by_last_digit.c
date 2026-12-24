// LeetCode #3448 bench -- C: the star arm
// (divisibility-rule casework on the last digit,
// prefix digit-sum frequencies for 3/6/9, suffix
// rules for 4/8, a 7-state residue DP for 7) on 40
// random cases from the LCG: digit strings of
// 40000..60000 digits, each digit 0..9. The
// checksum folds in each case's answer. Generation
// is inside the timed region.

#include <stdio.h>
#include <stdlib.h>

static long long count_substrings(const long long *digits, long long n) {
    long long ans = 0;
    long long freq3[3] = {1, 0, 0};
    long long freq9[9] = {1, 0, 0, 0, 0, 0, 0, 0, 0};
    long long digit_sum = 0;
    long long dp7[7] = {0, 0, 0, 0, 0, 0, 0};
    long long prev = 0, prev2 = 0;
    for (long long i = 0; i < n; i++) {
        long long d = digits[i];
        digit_sum += d;
        long long next7[7] = {0, 0, 0, 0, 0, 0, 0};
        for (long long r = 0; r < 7; r++)
            next7[(r * 10 + d) % 7] += dp7[r];
        next7[d % 7] += 1;
        for (long long r = 0; r < 7; r++) dp7[r] = next7[r];
        if (d == 1 || d == 2 || d == 5) {
            ans += i + 1;
        } else if (d == 3 || d == 6) {
            ans += freq3[digit_sum % 3];
        } else if (d == 9) {
            ans += freq9[digit_sum % 9];
        } else if (d == 4) {
            ans += 1;
            if (i >= 1 && (prev * 10 + d) % 4 == 0) ans += i;
        } else if (d == 8) {
            ans += 1;
            if (i >= 1 && (prev * 10 + d) % 8 == 0) ans += 1;
            if (i >= 2 && (prev2 * 100 + prev * 10 + d) % 8 == 0)
                ans += i - 1;
        } else if (d == 7) {
            ans += dp7[0];
        }
        freq3[digit_sum % 3] += 1;
        freq9[digit_sum % 9] += 1;
        prev2 = prev;
        prev = d;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3448;
    long long check = 0;
    long long *digits = malloc(60000 * sizeof(long long));
    for (int c = 0; c < 40; c++) {
        long long n = 40000 + next_random(&seed) % 20001;
        for (long long i = 0; i < n; i++)
            digits[i] = next_random(&seed) % 10;
        check = (check * 131 + count_substrings(digits, n)) %
                1000000007LL;
    }
    free(digits);
    printf("40 queries: checksum %lld\n", check);
    return 0;
}

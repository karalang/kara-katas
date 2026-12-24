// LeetCode #3519 bench -- C: the
// star arm (repeated string division to
// base b, then a tight / previous-digit /
// started digit DP, F(r) - F(l - 1)) on
// 400 queries. Each query draws two
// 100-digit decimal bounds from the LCG
// (seed 3519; first digit 1..9, then 99
// digits 0..9), orders them, then draws a
// base in 2..=10. Generation is inside
// the timed region for every
// implementation. The checksum folds each
// answer as check = (check * 131 + ans)
// % 1000000007.
#include <stdio.h>
#include <string.h>

#define MOD 1000000007LL

/* Base-b digits of the decimal string s
 * into out (most significant first),
 * returns the digit count. Repeated
 * division of the decimal digit array. */
static int to_base_digits(const char *s,
        long long b, int *out) {
    int digits[128];
    int n = (int)strlen(s);
    for (int i = 0; i < n; i++)
        digits[i] = s[i] - '0';
    if (n == 1 && digits[0] == 0) {
        out[0] = 0;
        return 1;
    }
    int reversed[400];
    int rn = 0;
    while (!(n == 1 && digits[0] == 0)) {
        int quotient[128];
        int qn = 0;
        long long rem = 0;
        for (int i = 0; i < n; i++) {
            long long cur = rem * 10 + digits[i];
            long long q = cur / b;
            rem = cur % b;
            if (qn > 0 || q > 0)
                quotient[qn++] = (int)q;
        }
        if (qn == 0)
            quotient[qn++] = 0;
        reversed[rn++] = (int)rem;
        memcpy(digits, quotient,
            sizeof(int) * (size_t)qn);
        n = qn;
    }
    for (int i = 0; i < rn; i++)
        out[i] = reversed[rn - 1 - i];
    return rn;
}

/* s minus one into out; s must not be "0". */
static void decrement_decimal(const char *s,
        char *out) {
    int digits[128];
    int n = (int)strlen(s);
    for (int i = 0; i < n; i++)
        digits[i] = s[i] - '0';
    int i = n - 1;
    while (digits[i] == 0) {
        digits[i] = 9;
        i--;
    }
    digits[i] -= 1;
    int start = 0;
    while (start + 1 < n && digits[start] == 0)
        start++;
    int o = 0;
    for (int j = start; j < n; j++)
        out[o++] = (char)('0' + digits[j]);
    out[o] = '\0';
}

static int bad_input(const char *l,
        const char *r, long long b) {
    if (b < 2 || b > 10)
        return 1;
    size_t ll = strlen(l), rl = strlen(r);
    if (ll == 0 || rl == 0)
        return 1;
    if (ll != rl)
        return ll > rl;
    return strcmp(l, r) > 0;
}

static long long count_leq_digits(
        const int *digits, int n, long long b) {
    long long loose[10] = {0};
    long long not_started = 0;
    long long tight_prev = 0;
    int tight_started = 0;
    int tight_alive = 1;
    for (int pos = 0; pos < n; pos++) {
        long long lim = digits[pos];
        long long next_loose[10] = {0};
        long long next_not_started = not_started;
        long long prefix = 0;
        for (long long d = 0; d < b; d++) {
            prefix = (prefix + loose[d]) % MOD;
            long long ways = prefix;
            if (d >= 1)
                ways += not_started;
            next_loose[d] = ways % MOD;
        }
        if (tight_alive) {
            for (long long d = 0; d < lim; d++) {
                if (!tight_started) {
                    if (d == 0)
                        next_not_started += 1;
                    else
                        next_loose[d] += 1;
                } else if (d >= tight_prev) {
                    next_loose[d] += 1;
                }
            }
        }
        memcpy(loose, next_loose, sizeof(loose));
        not_started = next_not_started % MOD;
        if (tight_alive) {
            if (!tight_started && lim == 0) {
            } else if (!tight_started) {
                tight_started = 1;
                tight_prev = lim;
            } else if (lim >= tight_prev) {
                tight_prev = lim;
            } else {
                tight_alive = 0;
            }
        }
    }
    long long total = not_started;
    for (long long d = 0; d < b; d++)
        total = (total + loose[d]) % MOD;
    if (tight_alive)
        total = (total + 1) % MOD;
    return total;
}

static long long count_leq_string(
        const char *s, long long b) {
    int digits[400];
    int n = to_base_digits(s, b, digits);
    return count_leq_digits(digits, n, b);
}

static long long count_numbers(const char *l,
        const char *r, long long b) {
    if (bad_input(l, r, b))
        return 0;
    long long ans = count_leq_string(r, b);
    if (strcmp(l, "0") != 0) {
        char dec[128];
        decrement_decimal(l, dec);
        ans -= count_leq_string(dec, b);
    }
    return (ans + MOD) % MOD;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static void gen_bound(long long *seed, char *out) {
    out[0] = (char)('0' + 1 + next_random(seed) % 9);
    for (int i = 1; i < 100; i++)
        out[i] = (char)('0' + next_random(seed) % 10);
    out[100] = '\0';
}

int main(void) {
    long long seed = 3519;
    long long check = 0;
    for (int q = 0; q < 400; q++) {
        char l[101], r[101];
        gen_bound(&seed, l);
        gen_bound(&seed, r);
        long long b = 2 + next_random(&seed) % 9;
        long long ans = strcmp(r, l) < 0
            ? count_numbers(r, l, b)
            : count_numbers(l, r, b);
        check = (check * 131 + ans) % MOD;
    }
    printf("400 queries: checksum %lld\n", check);
    return 0;
}

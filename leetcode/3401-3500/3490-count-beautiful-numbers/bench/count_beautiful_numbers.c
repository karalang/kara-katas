// LeetCode #3490 bench -- C: the star arm
// (memoized recursive digit DP over the bound
// digits, state (pos, tight, started, has_zero,
// sum, capped prod), pow10 shortcut for started
// has_zero non-tight states, answer F(r) -
// F(l - 1)) on 50 random ranges from the LCG
// (seed 3490): each range draws l in [1, 10^9)
// and a width in [0, 10^8) from two LCG draws
// apiece (one draw tops out at 32767), r capped
// at 999999999. Generation is inside the timed
// region. The checksum folds in each answer as
// (check * 131 + got) % 1000000007. The memo is
// an open-addressing hash table keyed by the
// state packed into one integer (pos, started,
// has_zero, sum, prod with prod capped at
// 2^6 * 3^4 * 5^2 * 7^2 = 6350400), cleared for
// each F call.
#include <stdio.h>
#include <string.h>

#define MEMO_SIZE 65536

static long long memo_keys[MEMO_SIZE];
static long long memo_vals[MEMO_SIZE];
static long long digits[10];
static int ndigits;

static long long cap_product(long long prod) {
    long long p = prod;
    if (p == 0) return 0;
    while (p % 128 == 0) p /= 2;
    while (p % 243 == 0) p /= 3;
    while (p % 125 == 0) p /= 5;
    while (p % 343 == 0) p /= 7;
    return p;
}

static long long pow10_ll(int n) {
    long long result = 1;
    for (int i = 0; i < n; i++) result *= 10;
    return result;
}

static long long state_key(int pos, int started, int has_zero,
                           long long sum, long long prod) {
    return ((((long long)pos * 2 + started) * 2 + has_zero) * 82
            + sum)
               * 6350401
           + prod;
}

static long long count_upto_rec(int pos, int tight, int started,
                                int has_zero, long long sum,
                                long long prod) {
    if (pos == ndigits) {
        if (started && (has_zero || prod % sum == 0)) return 1;
        return 0;
    }
    if (started && has_zero && !tight)
        return pow10_ll(ndigits - pos);
    long long key = state_key(pos, started, has_zero, sum, prod);
    unsigned slot = (unsigned)(key * 2654435761LL) & (MEMO_SIZE - 1);
    if (!tight) {
        while (memo_keys[slot] != 0 && memo_keys[slot] != key + 1)
            slot = (slot + 1) & (MEMO_SIZE - 1);
        if (memo_keys[slot] == key + 1) return memo_vals[slot];
    }
    long long limit = tight ? digits[pos] : 9;
    long long total = 0;
    for (long long d = 0; d <= limit; d++) {
        int next_tight = tight && d == limit;
        if (!started && d == 0) {
            total += count_upto_rec(pos + 1, next_tight, 0, 0, 0, 1);
        } else if (!started) {
            total += count_upto_rec(pos + 1, next_tight, 1, 0, d, d);
        } else if (d == 0) {
            total += count_upto_rec(pos + 1, next_tight, 1, 1, sum, 0);
        } else {
            total += count_upto_rec(pos + 1, next_tight, 1, has_zero,
                                    sum + d,
                                    cap_product(prod * d));
        }
    }
    if (!tight) {
        while (memo_keys[slot] != 0 && memo_keys[slot] != key + 1)
            slot = (slot + 1) & (MEMO_SIZE - 1);
        memo_keys[slot] = key + 1;
        memo_vals[slot] = total;
    }
    return total;
}

static long long count_upto(long long x) {
    if (x <= 0) return 0;
    ndigits = 0;
    long long rest = x;
    while (rest > 0) {
        digits[ndigits++] = rest % 10;
        rest /= 10;
    }
    for (int i = 0; i < ndigits / 2; i++) {
        long long tmp = digits[i];
        digits[i] = digits[ndigits - 1 - i];
        digits[ndigits - 1 - i] = tmp;
    }
    memset(memo_keys, 0, sizeof memo_keys);
    return count_upto_rec(0, 1, 0, 0, 0, 1);
}

static long long beautiful_numbers(long long l, long long r) {
    return count_upto(r) - count_upto(l - 1);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3490;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        long long d1 = next_random(&seed);
        long long d2 = next_random(&seed);
        long long l = 1 + (d1 * 32768 + d2) % 999999999;
        long long d3 = next_random(&seed);
        long long d4 = next_random(&seed);
        long long width = (d3 * 32768 + d4) % 100000000;
        long long r = l + width;
        if (r > 999999999) r = 999999999;
        check = (check * 131 + beautiful_numbers(l, r)) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}

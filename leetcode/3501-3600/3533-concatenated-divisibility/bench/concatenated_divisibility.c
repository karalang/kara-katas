// LeetCode #3533 bench -- C: the
// star arm (subset remainder bitsets
// with greedy lexicographic
// construction) on 40 cases of n = 13
// with values in 1..=100000 and k in
// 90..=100, drawn from the LCG (seed
// 3533: the 13 values, then k, per
// case). Generation is inside the
// timed region. The checksum folds in
// each case's answer (its length, then
// each element).
// The remainder bitsets are unsigned
// __int128 (k <= 100 fits); the subset
// table is a flat static array.
#include <stdio.h>
#include <stdlib.h>

#define MAXN 13
#define MASKS (1 << MAXN)

static unsigned __int128 dp[MASKS];
static int total_dig[MASKS];

static int digit_count(long long v) {
    int d = 1;
    while (v >= 10) {
        v /= 10;
        d++;
    }
    return d;
}

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

// Writes the answer into out and returns
// its length (0 when there is none).
static int concatenated_divisibility(
        const long long *nums, int n,
        long long k, long long *out) {
    if (n == 0)
        return 0;
    long long vals[MAXN];
    int dig[MAXN];
    for (int i = 0; i < n; i++)
        vals[i] = nums[i];
    qsort(vals, n, sizeof(long long), cmp_ll);
    for (int i = 0; i < n; i++)
        dig[i] = digit_count(vals[i]);
    int masks = 1 << n;
    total_dig[0] = 0;
    for (int mask = 1; mask < masks; mask++) {
        int i = __builtin_ctz((unsigned)mask);
        total_dig[mask] =
            total_dig[mask - (1 << i)] + dig[i];
    }
    long long pow10[MAXN * 6 + 1];
    pow10[0] = 1 % k;
    for (int i = 0; i < total_dig[masks - 1]; i++)
        pow10[i + 1] = pow10[i] * 10 % k;
    unsigned __int128 kmask =
        (((unsigned __int128)1 << k) - 1);
    dp[0] = 1;
    for (int mask = 1; mask < masks; mask++) {
        unsigned __int128 bits = 0;
        for (int i = 0; i < n; i++) {
            if (mask >> i & 1) {
                int sub = mask - (1 << i);
                long long s = (vals[i] % k)
                    * pow10[total_dig[sub]] % k;
                unsigned __int128 b = dp[sub];
                bits |= ((b << s) | (b >> (k - s)))
                    & kmask;
            }
        }
        dp[mask] = bits;
    }
    int mask = masks - 1;
    if ((dp[mask] & 1) == 0)
        return 0;
    int out_len = 0;
    long long r = 0;
    while (mask != 0) {
        long long prev = -1;
        for (int i = 0; i < n; i++) {
            if ((mask >> i & 1) && vals[i] != prev) {
                prev = vals[i];
                long long nr =
                    (r * pow10[dig[i]] + vals[i]) % k;
                int sub = mask - (1 << i);
                long long need = (k
                    - nr * pow10[total_dig[sub]] % k)
                    % k;
                if ((dp[sub] >> need) & 1) {
                    out[out_len++] = vals[i];
                    mask = sub;
                    r = nr;
                    break;
                }
            }
        }
    }
    return out_len;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check,
                             const long long *answer,
                             int len) {
    long long c =
        (check * 131 + len + 1) % 1000000007;
    for (int i = 0; i < len; i++)
        c = (c * 131 + answer[i]) % 1000000007;
    return c;
}

int main(void) {
    long long seed = 3533;
    long long check = 0;
    for (int tc = 0; tc < 40; tc++) {
        long long nums[MAXN];
        for (int i = 0; i < 13; i++)
            nums[i] =
                1 + next_random(&seed) % 100000;
        long long k = 90 + next_random(&seed) % 11;
        long long out[MAXN];
        int len = concatenated_divisibility(
            nums, 13, k, out);
        check = fold_answer(check, out, len);
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

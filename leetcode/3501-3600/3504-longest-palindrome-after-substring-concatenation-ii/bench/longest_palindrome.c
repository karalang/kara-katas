// LeetCode #3504 bench -- C: the star arm
// (Manacher start/end tables plus the two-row
// matching DP) on 150 random string pairs of
// length 300 over 'a'..'d' from the LCG (seed
// 3504: the 300 letters of s, then the 300 of
// t, per case). Generation is inside the timed
// region. The checksum folds in every answer.
#include <stdio.h>
#include <string.h>

#define N 300

static unsigned char sb[N];
static unsigned char tb[N];
static long long starts[N + 1];
static long long ends[N + 1];
static long long d1[N];
static long long d2[N];
static long long odd_at[N];
static long long even_at[N];
static long long prev_row[N + 1];
static long long cur_row[N + 1];

/* starts[p] = length of the longest palindrome
   in b starting at p (out[n] = 0), from
   Manacher's odd/even radii, bucketed by left
   edge and swept with a running maximum. */
static void pal_starts(const unsigned char *b, long long n, long long *out) {
    long long l = 0, r = -1;
    for (long long i = 0; i < n; i++) {
        long long k = 1;
        if (i <= r) {
            k = d1[l + r - i];
            if (r - i + 1 < k)
                k = r - i + 1;
        }
        while (i - k >= 0 && i + k < n && b[i - k] == b[i + k])
            k++;
        d1[i] = k;
        if (i + k - 1 > r) {
            l = i - k + 1;
            r = i + k - 1;
        }
    }
    l = 0;
    r = -1;
    for (long long i = 0; i < n; i++) {
        long long k = 0;
        if (i <= r) {
            k = d2[l + r - i + 1];
            if (r - i + 1 < k)
                k = r - i + 1;
        }
        while (i - k - 1 >= 0 && i + k < n && b[i - k - 1] == b[i + k])
            k++;
        d2[i] = k;
        if (i + k - 1 > r) {
            l = i - k;
            r = i + k - 1;
        }
    }
    for (long long i = 0; i < n; i++) {
        odd_at[i] = -1;
        even_at[i] = -1;
    }
    for (long long c = 0; c < n; c++) {
        long long lo = c - d1[c] + 1;
        if (c > odd_at[lo])
            odd_at[lo] = c;
        long long le = c - d2[c];
        if (c > even_at[le])
            even_at[le] = c;
    }
    long long mo = -1, me = -1;
    for (long long p = 0; p < n; p++) {
        if (odd_at[p] > mo)
            mo = odd_at[p];
        if (even_at[p] > me)
            me = even_at[p];
        long long odd = 2 * (mo - p) + 1;
        long long even = me > p ? 2 * (me - p) : 0;
        out[p] = odd > even ? odd : even;
    }
    out[n] = 0;
}

static long long longest_palindrome(void) {
    pal_starts(sb, N, starts);
    unsigned char rev_t[N];
    for (int i = 0; i < N; i++)
        rev_t[i] = tb[N - 1 - i];
    static long long rev_starts[N + 1];
    pal_starts(rev_t, N, rev_starts);
    for (long long j = 0; j <= N; j++)
        ends[j] = rev_starts[N - j];
    long long best = 0;
    memset(prev_row, 0, sizeof prev_row);
    for (long long i = N; i >= 0; i--) {
        for (long long j = 0; j <= N; j++) {
            long long k = 0;
            if (i < N && j > 0 && sb[i] == tb[j - 1])
                k = prev_row[j - 1] + 1;
            cur_row[j] = k;
            long long middle = starts[i + k] > ends[j - k]
                                   ? starts[i + k]
                                   : ends[j - k];
            if (2 * k + middle > best)
                best = 2 * k + middle;
        }
        memcpy(prev_row, cur_row, sizeof prev_row);
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3504;
    long long check = 0;
    for (int c = 0; c < 150; c++) {
        for (int i = 0; i < N; i++)
            sb[i] = (unsigned char)('a' + next_random(&seed) % 4);
        for (int i = 0; i < N; i++)
            tb[i] = (unsigned char)('a' + next_random(&seed) % 4);
        check = (check * 131 + longest_palindrome()) % 1000000007;
    }
    printf("150 random cases: checksum %lld\n", check);
    return 0;
}

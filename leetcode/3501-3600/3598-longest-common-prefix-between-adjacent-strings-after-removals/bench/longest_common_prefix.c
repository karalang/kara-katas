/*
 * Bench for LeetCode #3598: the star arm
 * (prefix/suffix maxima of the adjacent
 * LCPs plus the bridge pair) on 4000 cases
 * generated in the loop. Each case draws
 * from the LCG seeded 3598 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536 -- first
 * n uniform in 48..79, then a 24-letter
 * base over 'a'..'d'; each word is a prefix
 * of the base truncated to 8..23 letters
 * plus a random suffix of 4..15 letters
 * over 'a'..'d', so adjacent and bridge
 * pairs share long prefixes and the LCP
 * scans do real work. Generation is inside
 * the timed region for every
 * implementation. The sink folds every
 * answer as check = (check * 131 + ans + 1)
 * % 1000000007 and prints "4000 cases:
 * checksum N".
 */

#include <stdio.h>

typedef long long i64;

static i64 lcp_len(const char *a, i64 alen,
                   const char *b, i64 blen) {
    i64 k = 0;
    while (k < alen && k < blen
            && a[k] == b[k]) {
        k++;
    }
    return k;
}

/* words[i] is a row of the flat buffer with
 * stride 40; lens[i] its length. */
static void longest_common_prefix(
        const char *words, const i64 *lens,
        i64 n, i64 *ans) {
    for (i64 i = 0; i < n; i++) ans[i] = 0;
    if (n <= 1) return;
    i64 m = n - 1;
    i64 adj[79], pref[79], suff[79];
    for (i64 i = 0; i < m; i++) {
        adj[i] = lcp_len(words + i * 40, lens[i],
                         words + (i + 1) * 40,
                         lens[i + 1]);
    }
    i64 cur = 0;
    for (i64 i = 0; i < m; i++) {
        if (adj[i] > cur) cur = adj[i];
        pref[i] = cur;
    }
    cur = 0;
    for (i64 i = m - 1; i >= 0; i--) {
        if (adj[i] > cur) cur = adj[i];
        suff[i] = cur;
    }
    for (i64 i = 0; i < n; i++) {
        i64 best = 0;
        if (i >= 2 && pref[i - 2] > best) {
            best = pref[i - 2];
        }
        if (i + 1 < m && suff[i + 1] > best) {
            best = suff[i + 1];
        }
        if (i > 0 && i < n - 1) {
            i64 bridge = lcp_len(
                words + (i - 1) * 40, lens[i - 1],
                words + (i + 1) * 40, lens[i + 1]);
            if (bridge > best) best = bridge;
        }
        ans[i] = best;
    }
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3598;
    i64 check = 0;
    static char words[80][40];
    i64 lens[80];
    i64 ans[80];
    for (i64 c = 0; c < 4000; c++) {
        i64 n = 48 + next_random(&seed) % 32;
        char base[24];
        for (i64 j = 0; j < 24; j++) {
            base[j] = (char)(97
                + next_random(&seed) % 4);
        }
        for (i64 i = 0; i < n; i++) {
            i64 plen = 8 + next_random(&seed) % 16;
            i64 slen = 4 + next_random(&seed) % 12;
            i64 len = 0;
            for (i64 j = 0; j < plen; j++) {
                words[i][len++] = base[j];
            }
            for (i64 j = 0; j < slen; j++) {
                words[i][len++] = (char)(97
                    + next_random(&seed) % 4);
            }
            words[i][len] = '\0';
            lens[i] = len;
        }
        longest_common_prefix(&words[0][0], lens,
                              n, ans);
        for (i64 i = 0; i < n; i++) {
            check = (check * 131 + ans[i] + 1)
                % 1000000007;
        }
    }
    printf("4000 cases: checksum %lld\n", check);
    return 0;
}

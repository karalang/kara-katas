/* Bench for LeetCode #3579: the star arm on
 * 40 cases of n = 100 (the constraint
 * ceiling), generated in the loop from the
 * LCG (seed 3579, continuing across cases):
 * each word is 100 letters drawn uniform
 * over a-z, word1 first, then word2.
 * Generation is inside the timed region for
 * every implementation. The sink folds every
 * answer as check = (check * 131 + got %
 * 1000000007) % 1000000007 and prints
 * "40 cases: checksum N". */

#include <stdio.h>
#include <string.h>

typedef long long i64;

static i64 min_operations(const char *word1,
                          const char *word2) {
    i64 a[100];
    i64 b[100];
    i64 n = (i64)strlen(word1);
    for (i64 i = 0; i < n; i++) {
        a[i] = word1[i] - 'a';
        b[i] = word2[i] - 'a';
    }
    i64 dp[101];
    for (i64 i = 0; i <= n; i++) {
        dp[i] = 1000000;
    }
    dp[0] = 0;
    i64 wait[676] = {0};
    i64 touched[676];
    i64 rwait[676] = {0};
    i64 rtouched[676];
    for (i64 l = 0; l < n; l++) {
        i64 mism = 0;
        i64 pairs = 0;
        i64 ntouched = 0;
        for (i64 r = l + 1; r <= n; r++) {
            i64 i = r - 1;
            if (a[i] != b[i]) {
                mism += 1;
                i64 rev = b[i] * 26 + a[i];
                if (wait[rev] > 0) {
                    wait[rev] -= 1;
                    pairs += 1;
                } else {
                    i64 cell = a[i] * 26 + b[i];
                    if (wait[cell] == 0) {
                        touched[ntouched++] = cell;
                    }
                    wait[cell] += 1;
                }
            }
            i64 best = mism - pairs;
            if (best > 1) {
                i64 rmism = 0;
                i64 rpairs = 0;
                i64 nrtouched = 0;
                for (i64 t = l; t < r; t++) {
                    i64 x = a[l + r - 1 - t];
                    i64 y = b[t];
                    if (x != y) {
                        rmism += 1;
                        i64 rev = y * 26 + x;
                        if (rwait[rev] > 0) {
                            rwait[rev] -= 1;
                            rpairs += 1;
                        } else {
                            i64 cell = x * 26 + y;
                            if (rwait[cell] == 0) {
                                rtouched[nrtouched++]
                                    = cell;
                            }
                            rwait[cell] += 1;
                        }
                        if (1 + rmism - rpairs
                                >= best) {
                            break;
                        }
                    }
                }
                i64 rcost = 1 + rmism - rpairs;
                if (rcost < best) {
                    best = rcost;
                }
                for (i64 k = 0; k < nrtouched;
                        k++) {
                    rwait[rtouched[k]] = 0;
                }
            }
            i64 cand = dp[l] + best;
            if (cand < dp[r]) {
                dp[r] = cand;
            }
        }
        for (i64 k = 0; k < ntouched; k++) {
            wait[touched[k]] = 0;
        }
    }
    return dp[n];
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3579;
    i64 check = 0;
    char word1[101];
    char word2[101];
    for (int c = 0; c < 40; c++) {
        for (int i = 0; i < 100; i++) {
            word1[i] = (char)('a'
                + next_random(&seed) % 26);
        }
        word1[100] = '\0';
        for (int i = 0; i < 100; i++) {
            word2[i] = (char)('a'
                + next_random(&seed) % 26);
        }
        word2[100] = '\0';
        i64 got = min_operations(word1, word2);
        check = (check * 131
            + got % 1000000007LL) % 1000000007LL;
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

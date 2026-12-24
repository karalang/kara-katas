// LeetCode #3441 bench -- C: the star arm (suffix DP
// over position, last letter and run capped at 3,
// then greedy reconstruction) on 60 random captions
// from the LCG, each 3000..5000 letters over the full
// alphabet. The checksum folds in each answer
// character by character. Generation is inside the
// timed region. The DP table is malloc'd per case, as
// the other implementations allocate theirs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long llabs_(long long x) { return x < 0 ? -x : x; }

// Writes the answer into out (capacity n) and returns
// its length.
static long long minimum_cost_good_caption(const unsigned char *caption,
                                           long long n,
                                           unsigned char *out) {
    if (n < 3) return 0;
    const long long inf = 1000000000;
    long long *a = malloc(n * sizeof(long long));
    for (long long i = 0; i < n; i++) a[i] = caption[i] - 97;
    long long *dp = malloc((n + 1) * 78 * sizeof(long long));
    for (long long i = 0; i < (n + 1) * 78; i++) dp[i] = inf;
    for (long long c = 0; c < 26; c++) dp[n * 78 + 52 + c] = 0;
    for (long long pos = n - 1; pos >= 0; pos--) {
        long long av = a[pos];
        long long best1 = inf * 2, best2 = inf * 2, argbest = -1;
        for (long long c = 0; c < 26; c++) {
            long long v = llabs_(c - av) + dp[(pos + 1) * 78 + c];
            if (v < best1) {
                best2 = best1;
                best1 = v;
                argbest = c;
            } else if (v < best2) {
                best2 = v;
            }
        }
        for (long long c = 0; c < 26; c++) {
            long long stay = llabs_(c - av);
            dp[pos * 78 + c] = stay + dp[(pos + 1) * 78 + 26 + c];
            dp[pos * 78 + 26 + c] = stay + dp[(pos + 1) * 78 + 52 + c];
            long long sw = (c == argbest) ? best2 : best1;
            long long cont = stay + dp[(pos + 1) * 78 + 52 + c];
            dp[pos * 78 + 52 + c] = cont < sw ? cont : sw;
        }
    }
    long long budget = inf * 2;
    for (long long c = 0; c < 26; c++) {
        long long v = llabs_(c - a[0]) + dp[78 + c];
        if (v < budget) budget = v;
    }
    long long prev = 26, run = 0;
    for (long long pos = 0; pos < n; pos++) {
        for (long long c = 0; c < 26; c++) {
            if (prev != 26 && c != prev && run < 3) continue;
            long long next_cost =
                (c == prev)
                    ? dp[(pos + 1) * 78 + (run == 1 ? 26 : 52) + c]
                    : dp[(pos + 1) * 78 + c];
            if (llabs_(c - a[pos]) + next_cost == budget) {
                out[pos] = (unsigned char)('a' + c);
                budget = next_cost;
                run = (c == prev) ? (run + 1 < 3 ? run + 1 : 3) : 1;
                prev = c;
                break;
            }
        }
    }
    free(a);
    free(dp);
    return n;
}

static long long fold_answer(long long check, const unsigned char *ans,
                             long long len) {
    if (len == 0) return check * 131 % 1000000007;
    for (long long i = 0; i < len; i++) {
        check = (check * 131 + ans[i] - 96) % 1000000007;
    }
    return check;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3441;
    long long check = 0;
    unsigned char *s = malloc(5000);
    unsigned char *out = malloc(5000);
    for (int q = 0; q < 60; q++) {
        long long n = 3000 + next_random(&seed) % 2001;
        for (long long i = 0; i < n; i++) {
            s[i] = (unsigned char)('a' + next_random(&seed) % 26);
        }
        long long len = minimum_cost_good_caption(s, n, out);
        check = fold_answer(check, out, len);
    }
    free(s);
    free(out);
    printf("60 queries: checksum %lld\n", check);
    return 0;
}

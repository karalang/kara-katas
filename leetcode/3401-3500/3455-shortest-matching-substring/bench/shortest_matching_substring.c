// LeetCode #3455 bench -- C: the star arm (split p into three
// parts, KMP occurrence lists, nearest-combine by binary
// search) on 500 random cases from the LCG: s of 8000..12000
// letters over a..d, pattern parts of 2..5 letters over a..d.
// The checksum folds in each case's answer. Occurrence lists
// live in caller-owned buffers, as the other implementations
// allocate theirs per case.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long occurrences(const char *h, long long n, const char *pat,
                             long long m, long long *out) {
    if (m == 0) {
        for (long long i = 0; i <= n; i++) out[i] = i;
        return n + 1;
    }
    if (m > n) return 0;
    long long lps[64];
    memset(lps, 0, sizeof(lps));
    long long len = 0;
    long long i = 1;
    while (i < m) {
        if (pat[i] == pat[len]) {
            lps[i] = ++len;
            i++;
        } else if (len > 0) {
            len = lps[len - 1];
        } else {
            i++;
        }
    }
    long long count = 0;
    long long j = 0;
    long long i2 = 0;
    while (i2 < n) {
        if (h[i2] == pat[j]) {
            i2++;
            j++;
            if (j == m) {
                out[count++] = i2 - m;
                j = lps[j - 1];
            }
        } else if (j > 0) {
            j = lps[j - 1];
        } else {
            i2++;
        }
    }
    return count;
}

static long long lower_bound(const long long *v, long long count,
                             long long target) {
    long long lo = 0, hi = count;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (v[mid] < target) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static long long shortest_matching_substring(const char *s, long long n,
                                             char parts[3][8],
                                             long long lens[3],
                                             long long *oa, long long *ob,
                                             long long *oc) {
    long long na = occurrences(s, n, parts[0], lens[0], oa);
    long long nb = occurrences(s, n, parts[1], lens[1], ob);
    long long nc = occurrences(s, n, parts[2], lens[2], oc);
    long long best = -1;
    for (long long ai = 0; ai < na; ai++) {
        long long a = oa[ai];
        long long bi = lower_bound(ob, nb, a + lens[0]);
        if (bi >= nb) continue;
        long long b = ob[bi];
        long long ci = lower_bound(oc, nc, b + lens[1]);
        if (ci >= nc) continue;
        long long cand = oc[ci] + lens[2] - a;
        if (best == -1 || cand < best) best = cand;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3455;
    long long check = 0;
    char *s = malloc(12001);
    long long *oa = malloc(12001 * sizeof(long long));
    long long *ob = malloc(12001 * sizeof(long long));
    long long *oc = malloc(12001 * sizeof(long long));
    for (int c = 0; c < 500; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('a' + next_random(&seed) % 4);
        }
        s[n] = '\0';
        char parts[3][8];
        long long lens[3];
        for (int part = 0; part < 3; part++) {
            long long plen = 2 + next_random(&seed) % 4;
            lens[part] = plen;
            for (long long j = 0; j < plen; j++) {
                parts[part][j] = (char)('a' + next_random(&seed) % 4);
            }
            parts[part][plen] = '\0';
        }
        check = (check * 131 +
                 shortest_matching_substring(s, n, parts, lens, oa, ob, oc)) %
                1000000007;
    }
    free(s);
    free(oa);
    free(ob);
    free(oc);
    printf("500 random cases: checksum %lld\n", check);
    return 0;
}

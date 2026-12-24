// LeetCode #3458 bench -- C: the star arm (candidate
// intervals from each letter's first occurrence, expanded
// to cover the last occurrence of every letter met, then
// greedy by right end) on 2000 random block strings from
// the LCG: 4..8 blocks, each 800..1400 copies of one letter
// drawn from a..f, k in 1..4 -- repeated block letters are
// what make some blocks special and others not. The
// checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp_pair(const void *a, const void *b) {
    const long long *x = a;
    const long long *y = b;
    if (x[0] != y[0]) return x[0] < y[0] ? -1 : 1;
    if (x[1] != y[1]) return x[1] < y[1] ? -1 : 1;
    return 0;
}

static int max_substring_length(const char *s, long long n, long long k) {
    long long first[26], last[26];
    for (int c = 0; c < 26; c++) {
        first[c] = n;
        last[c] = -1;
    }
    for (long long i = 0; i < n; i++) {
        int c = s[i] - 'a';
        if (i < first[c]) first[c] = i;
        last[c] = i;
    }
    long long candidates[26][2];
    int ncand = 0;
    for (int c = 0; c < 26; c++) {
        if (last[c] < 0) continue;
        long long i = first[c];
        long long r = last[c];
        int ok = 1;
        for (long long j = i; j <= r; j++) {
            int d = s[j] - 'a';
            if (first[d] < i) {
                ok = 0;
                break;
            }
            if (last[d] > r) r = last[d];
        }
        if (ok && !(i == 0 && r == n - 1)) {
            candidates[ncand][0] = r;
            candidates[ncand][1] = i;
            ncand++;
        }
    }
    qsort(candidates, ncand, sizeof candidates[0], cmp_pair);
    long long count = 0, prev_end = -1;
    for (int t = 0; t < ncand; t++) {
        if (candidates[t][1] > prev_end) {
            count++;
            prev_end = candidates[t][0];
        }
    }
    return count >= k;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3458;
    long long check = 0;
    char *s = malloc(8 * 1400);
    for (int c = 0; c < 2000; c++) {
        long long blocks = 4 + next_random(&seed) % 5;
        long long k = 1 + next_random(&seed) % 4;
        long long n = 0;
        for (long long b = 0; b < blocks; b++) {
            long long letter = next_random(&seed) % 6;
            long long len = 800 + next_random(&seed) % 601;
            memset(s + n, (int)('a' + letter), (size_t)len);
            n += len;
        }
        check = (check * 131 + max_substring_length(s, n, k)) % 1000000007;
    }
    free(s);
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2573 bench -- C: the star arm (greedy
   assignment by positive entries, verified by
   recomputing the LCP matrix) on 40 random cases from
   the LCG: a string of length 128..512 over 4 letters,
   its LCP matrix built inside the timed region, then
   solved. 4926905 matrix entries in all. The matrix is
   one flat allocation where the others allocate a vector
   of rows. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int verify_codes(const long long *codes,
                        const long long *lcp, long long n) {
    static long long buf_a[513];
    static long long buf_b[513];
    long long *next_row = buf_a;
    long long *cur_row = buf_b;
    for (long long j = 0; j <= n; j++) {
        next_row[j] = 0;
        cur_row[j] = 0;
    }
    for (long long i = n - 1; i >= 0; i--) {
        for (long long j = n - 1; j >= 0; j--) {
            cur_row[j] = codes[i] == codes[j]
                ? 1 + next_row[j + 1] : 0;
            if (cur_row[j] != lcp[i * n + j]) {
                return 0;
            }
        }
        long long *t = next_row;
        next_row = cur_row;
        cur_row = t;
    }
    return 1;
}

/* writes the answer into out (n + 1 bytes), returns its
   length, 0 when no string fits */
static long long find_the_string(const long long *lcp,
                                 long long n, char *out) {
    static long long codes[512];
    if (n == 0) {
        return 0;
    }
    for (long long i = 0; i < n; i++) {
        codes[i] = -1;
    }
    long long next_letter = 0;
    for (long long i = 0; i < n; i++) {
        if (codes[i] < 0) {
            if (next_letter >= 26) {
                return 0;
            }
            codes[i] = next_letter++;
        }
        for (long long j = i + 1; j < n; j++) {
            if (lcp[i * n + j] > 0) {
                if (codes[j] >= 0 && codes[j] != codes[i]) {
                    return 0;
                }
                codes[j] = codes[i];
            }
        }
    }
    if (!verify_codes(codes, lcp, n)) {
        return 0;
    }
    for (long long i = 0; i < n; i++) {
        out[i] = (char)('a' + codes[i]);
    }
    out[n] = '\0';
    return n;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check, const char *s,
                             long long len) {
    long long h = (check * 131 + len + 1) % 1000000007;
    for (long long i = 0; i < len; i++) {
        h = (h * 131 + (s[i] - 'a') + 1) % 1000000007;
    }
    return h;
}

int main(void) {
    long long seed = 2573;
    long long check = 0;
    static long long codes[512];
    static char out[513];
    for (int c = 0; c < 40; c++) {
        long long n = 128 + next_random(&seed) % 385;
        for (long long i = 0; i < n; i++) {
            codes[i] = next_random(&seed) % 4;
        }
        long long *m = malloc((size_t)(n * n)
                               * sizeof(long long));
        for (long long i = n - 1; i >= 0; i--) {
            for (long long j = n - 1; j >= 0; j--) {
                if (codes[i] == codes[j]) {
                    long long diag = (i + 1 < n && j + 1 < n)
                        ? m[(i + 1) * n + (j + 1)] : 0;
                    m[i * n + j] = diag + 1;
                } else {
                    m[i * n + j] = 0;
                }
            }
        }
        long long len = find_the_string(m, n, out);
        check = fold_answer(check, out, len);
        free(m);
    }
    printf("40 random cases: checksum %lld\n", check);
    return 0;
}

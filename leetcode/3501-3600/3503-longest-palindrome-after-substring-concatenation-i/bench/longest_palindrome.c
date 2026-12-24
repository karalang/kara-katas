// LeetCode #3503 bench -- C: the star arm
// (palindrome bounds by centre expansion plus
// the match-run DP, combined at every boundary)
// on 10000 random string pairs of length 30
// (the constraint maximum) over a..d from the
// LCG (seed 3503). Generation is inside the
// timed region. The checksum folds in every
// answer.
#include <stdio.h>

#define N 30

static unsigned char sb[N];
static unsigned char tb[N];
static long long s_start[N + 1];
static long long t_end[N + 1];
static long long run[N][N];

// For each boundary, the longest palindromic
// substring starting there (start) and the
// longest ending there (end), 0 for empty.
static void pal_bounds(const unsigned char *b,
                       long long *start, long long *end) {
    for (int i = 0; i <= N; i++) {
        start[i] = 0;
        end[i] = 0;
    }
    for (int center = 0; center < N; center++) {
        int lo = center;
        int hi = center;
        while (lo >= 0 && hi < N && b[lo] == b[hi]) {
            long long len = hi - lo + 1;
            if (len > start[lo])
                start[lo] = len;
            if (len > end[hi + 1])
                end[hi + 1] = len;
            lo--;
            hi++;
        }
        lo = center - 1;
        hi = center;
        while (lo >= 0 && hi < N && b[lo] == b[hi]) {
            long long len = hi - lo + 1;
            if (len > start[lo])
                start[lo] = len;
            if (len > end[hi + 1])
                end[hi + 1] = len;
            lo--;
            hi++;
        }
    }
}

static long long longest_palindrome(void) {
    static long long s_end[N + 1];
    static long long t_start[N + 1];
    pal_bounds(sb, s_start, s_end);
    pal_bounds(tb, t_start, t_end);
    // run[i][j]: how far s backwards from i
    // matches t forwards from j.
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            if (sb[i] == tb[j]) {
                long long v = 1;
                if (i > 0 && j + 1 < N)
                    v += run[i - 1][j + 1];
                run[i][j] = v;
            } else {
                run[i][j] = 0;
            }
        }
    }
    long long ans = 0;
    for (int q = 0; q <= N; q++) {
        long long best_a = 0;
        if (q < N) {
            for (int i = 0; i < N; i++) {
                if (run[i][q] > best_a)
                    best_a = run[i][q];
            }
        }
        if (t_end[q] + 2 * best_a > ans)
            ans = t_end[q] + 2 * best_a;
    }
    for (int p = 0; p <= N; p++) {
        long long best_b = 0;
        if (p > 0) {
            for (int j = 0; j < N; j++) {
                if (run[p - 1][j] > best_b)
                    best_b = run[p - 1][j];
            }
        }
        if (s_start[p] + 2 * best_b > ans)
            ans = s_start[p] + 2 * best_b;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3503;
    long long check = 0;
    for (int c = 0; c < 10000; c++) {
        for (int i = 0; i < N; i++)
            sb[i] = (unsigned char)('a' + next_random(&seed) % 4);
        for (int i = 0; i < N; i++)
            tb[i] = (unsigned char)('a' + next_random(&seed) % 4);
        check = (check * 131 + longest_palindrome()) % 1000000007;
    }
    printf("10000 random cases: checksum %lld\n", check);
    return 0;
}

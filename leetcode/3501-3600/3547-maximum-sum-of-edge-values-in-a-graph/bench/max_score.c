// LeetCode #3547 bench -- C: the star
// arm (closed form: Q - (2n - 1) on a
// path, Q - (2n - 3) on a cycle, with
// Q = 1^2 + ... + n^2) on 200 connected
// graphs generated in the loop from the
// LCG (seed 3547). Each graph has
// n = 10000 nodes in a single path, or
// a single cycle when its kind draw is
// 0 mod 3, with the node order along
// the path or cycle relabelled by a
// Fisher-Yates shuffle driven by the
// same LCG. Generation is inside the
// timed region; the arm itself reads
// only n and the edge count. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.

#include <stdio.h>

static long long max_score(long long n,
                           long long m) {
    if (n <= 1) return 0;
    long long q =
        n * (n + 1) * (2 * n + 1) / 6;
    if (m == n) return q - (2 * n - 3);
    return q - (2 * n - 1);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long n = 10000;
    long long seed = 3547;
    long long check = 0;
    static long long perm[10000];
    static long long edges[10000][2];
    for (long long c = 0; c < 200; c++) {
        long long kind =
            next_random(&seed) % 3;
        for (long long i = 0; i < n; i++)
            perm[i] = i;
        for (long long i = n - 1; i >= 1;
             i--) {
            long long j =
                next_random(&seed) % (i + 1);
            long long tmp = perm[i];
            perm[i] = perm[j];
            perm[j] = tmp;
        }
        long long m = 0;
        for (long long k = 0; k < n - 1; k++) {
            edges[m][0] = perm[k];
            edges[m][1] = perm[k + 1];
            m++;
        }
        if (kind == 0) {
            edges[m][0] = perm[n - 1];
            edges[m][1] = perm[0];
            m++;
        }
        long long got = max_score(n, m);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}

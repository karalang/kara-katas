// LeetCode #3540 bench -- C: the star arm
// (prefix sums in both directions, O(1)
// per leg) on 6000 cases generated in the
// loop from the LCG (seed 3540). Each case
// has n = 1000 houses and 1000 queries:
// the 1000 forward edges, then the 1000
// backward edges, are each 1 + 3 * draw
// (draw = seed / 65536 after advancing
// seed = (seed * 1103515245 + 12345) %
// 2147483648, so edges lie in 1..=98302),
// and each query is draw % 1000, bumped by
// one modulo 1000 when it would repeat the
// previous house (house 0 before the first
// query). Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got) %
// 1000000007.
#include <stdio.h>
#include <stdlib.h>

static long long min_time(const long long *forward,
                          const long long *backward,
                          const long long *queries,
                          long long n,
                          long long qlen) {
    long long *pref_f = malloc((n + 1)
        * sizeof(long long));
    long long *pref_b = malloc((n + 1)
        * sizeof(long long));
    pref_f[0] = 0;
    pref_b[0] = 0;
    for (long long i = 0; i < n; i++) {
        pref_f[i + 1] = pref_f[i] + forward[i];
        pref_b[i + 1] = pref_b[i] + backward[i];
    }
    long long total_f = pref_f[n];
    long long total_b = pref_b[n];
    long long cur = 0;
    long long total = 0;
    for (long long k = 0; k < qlen; k++) {
        long long t = queries[k];
        long long cost_f = t >= cur
            ? pref_f[t] - pref_f[cur]
            : pref_f[t] + total_f - pref_f[cur];
        long long cost_b = cur >= t
            ? pref_b[cur + 1] - pref_b[t + 1]
            : pref_b[cur + 1] + total_b
                  - pref_b[t + 1];
        total += cost_f < cost_b ? cost_f : cost_b;
        cur = t;
    }
    free(pref_f);
    free(pref_b);
    return total;
}

int main(void) {
    long long seed = 3540;
    long long check = 0;
    for (long long c = 0; c < 6000; c++) {
        long long *forward = malloc(1000
            * sizeof(long long));
        long long *backward = malloc(1000
            * sizeof(long long));
        long long *queries = malloc(1000
            * sizeof(long long));
        for (long long i = 0; i < 1000; i++) {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            forward[i] = 1 + (seed / 65536) * 3;
        }
        for (long long i = 0; i < 1000; i++) {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            backward[i] = 1 + (seed / 65536) * 3;
        }
        long long prev = 0;
        for (long long i = 0; i < 1000; i++) {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            long long q = (seed / 65536) % 1000;
            if (q == prev) {
                q = (q + 1) % 1000;
            }
            queries[i] = q;
            prev = q;
        }
        check = (check * 131
            + min_time(forward, backward, queries,
                1000, 1000)) % 1000000007;
        free(forward);
        free(backward);
        free(queries);
    }
    printf("6000 cases: checksum %lld\n", check);
    return 0;
}

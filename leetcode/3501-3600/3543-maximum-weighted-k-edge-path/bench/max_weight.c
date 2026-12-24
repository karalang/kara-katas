// LeetCode #3543 bench -- C: the star arm
// (boolean (node, sum) DP iterated exactly
// k steps) on 80 DAGs generated in the
// loop from the LCG (seed 3543). Each case
// has n = 100: a backbone chain i -> i + 1
// whose weights 1..=10 are drawn first (so
// 20-edge walks certainly exist), then for
// each pair j >= i + 2 one draw, an edge
// i -> j when the draw is 0 mod 24, weight
// from the next draw -- about 300 edges,
// no duplicates, DAG by label order. The
// arm is asked k = 20, t = 600; generation
// is inside the timed region. The checksum
// folds in every answer as check =
// (check * 131 + got + 1) % 1000000007.
#include <stdio.h>
#include <string.h>

static long long max_weight(long long n,
                            long long edges[][3],
                            long long m,
                            long long k,
                            long long t) {
    static unsigned char cur[100 * 601];
    static unsigned char next[100 * 601];
    if (k == 0) return 0;
    long long width = t < 10 * k + 1 ? t : 10 * k + 1;
    memset(cur, 0, (size_t)(n * width));
    for (long long node = 0; node < n; node++)
        cur[node * width] = 1;
    for (long long step = 0; step < k; step++) {
        memset(next, 0, (size_t)(n * width));
        for (long long e = 0; e < m; e++) {
            long long u = edges[e][0];
            long long v = edges[e][1];
            long long w = edges[e][2];
            for (long long s = 0; s < width - w; s++)
                if (cur[u * width + s])
                    next[v * width + s + w] = 1;
        }
        memcpy(cur, next, (size_t)(n * width));
    }
    for (long long s = width - 1; s >= 0; s--)
        for (long long node = 0; node < n; node++)
            if (cur[node * width + s]) return s;
    return -1;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long n = 100;
    long long seed = 3543;
    long long check = 0;
    static long long edges[8192][3];
    for (long long c = 0; c < 80; c++) {
        long long m = 0;
        for (long long i = 0; i < n - 1; i++) {
            long long w = 1 + next_random(&seed) % 10;
            edges[m][0] = i;
            edges[m][1] = i + 1;
            edges[m][2] = w;
            m++;
        }
        for (long long i = 0; i < n; i++)
            for (long long j = i + 2; j < n; j++)
                if (next_random(&seed) % 24 == 0) {
                    long long w =
                        1 + next_random(&seed) % 10;
                    edges[m][0] = i;
                    edges[m][1] = j;
                    edges[m][2] = w;
                    m++;
                }
        long long got =
            max_weight(n, edges, m, 20, 600);
        check = (check * 131 + got + 1) % 1000000007;
    }
    printf("80 cases: checksum %lld\n", check);
    return 0;
}

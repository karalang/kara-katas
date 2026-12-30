/* Bench for LeetCode #3710: the star arm
 * on 60 cases of 90 points, coordinates in
 * -1000..999 from the LCG seeded 3710,
 * continuing across cases; generation is
 * inside the timed region. Sink folds each
 * answer with (check * 131 + ans) %
 * 1000000007. */
#include <stdio.h>
#include <stdlib.h>

#define N 90

static long long dist(long long pts[][2],
        int i, int j) {
    return llabs(pts[i][0] - pts[j][0])
        + llabs(pts[i][1] - pts[j][1]);
}

static int bipartite(long long pts[][2],
        long long d) {
    long long color[N];
    for (int i = 0; i < N; i++) color[i] = -1;
    for (int s = 0; s < N; s++) {
        if (color[s] >= 0) continue;
        color[s] = 0;
        int stack[N];
        int sp = 0;
        stack[sp++] = s;
        while (sp > 0) {
            int u = stack[--sp];
            for (int v = 0; v < N; v++) {
                if (v != u && dist(pts, u, v) < d) {
                    if (color[v] == color[u])
                        return 0;
                    if (color[v] < 0) {
                        color[v] = 1 - color[u];
                        stack[sp++] = v;
                    }
                }
            }
        }
    }
    return 1;
}

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long max_partition_factor(
        long long pts[][2]) {
    static long long distances[N * (N - 1) / 2];
    int m = 0;
    for (int i = 0; i < N; i++)
        for (int j = i + 1; j < N; j++)
            distances[m++] = dist(pts, i, j);
    qsort(distances, m, sizeof(long long),
        cmp_ll);
    long long lo = 0, hi = m - 1, best = 0;
    while (lo <= hi) {
        long long mid = (lo + hi) / 2;
        if (bipartite(pts, distances[mid])) {
            best = distances[mid];
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3710;
    long long check = 0;
    for (int c = 0; c < 60; c++) {
        long long pts[N][2];
        for (int t = 0; t < N; t++) {
            pts[t][0] = next_random(&seed) % 2000
                - 1000;
            pts[t][1] = next_random(&seed) % 2000
                - 1000;
        }
        check = (check * 131
            + max_partition_factor(pts))
            % 1000000007LL;
    }
    printf("60 cases: checksum %lld\n", check);
    return 0;
}

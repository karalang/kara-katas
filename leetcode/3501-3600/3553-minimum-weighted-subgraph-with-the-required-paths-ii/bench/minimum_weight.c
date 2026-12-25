// LeetCode #3553 bench -- C: the
// star arm (binary-lifting LCA plus
// root distances, answer half the sum
// of the three pairwise distances) on
// 40 recursive trees of n = 10000
// nodes with 10000 queries each,
// generated in the loop from the LCG
// (seed 3553): node i attaches to a
// drawn earlier node with a drawn
// weight (1 + draw % 100000), then
// each query draws three terminals.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 1) % 1000000007.

#include <stdio.h>
#include <string.h>

#define N 10000
#define Q 10000
#define LEVELS 17

static long long edges[N - 1][3];
static long long queries[Q][3];
static long long head[N];
static long long adj_to[2 * (N - 1)];
static long long adj_w[2 * (N - 1)];
static long long adj_next[2 * (N - 1)];
static long long up[LEVELS][N];
static long long depth[N];
static long long dist[N];
static unsigned char seen[N];
static long long stack_node[N];
static long long stack_parent[N];

static long long lca(long long a, long long b) {
    if (depth[a] < depth[b]) {
        long long tmp = a;
        a = b;
        b = tmp;
    }
    long long diff = depth[a] - depth[b];
    long long k = 0;
    while (diff > 0) {
        if (diff % 2 == 1)
            a = up[k][a];
        diff /= 2;
        k++;
    }
    if (a == b)
        return a;
    for (k = LEVELS - 1; k >= 0; k--) {
        if (up[k][a] != up[k][b]) {
            a = up[k][a];
            b = up[k][b];
        }
    }
    return up[0][a];
}

static long long tree_dist(long long a,
                           long long b) {
    long long w = lca(a, b);
    return dist[a] + dist[b] - 2 * dist[w];
}

static void minimum_weight(long long *ans) {
    long long n = N;
    for (long long i = 0; i < n; i++)
        head[i] = -1;
    long long m = 0;
    for (long long i = 0; i < n - 1; i++) {
        long long u = edges[i][0];
        long long v = edges[i][1];
        long long w = edges[i][2];
        adj_to[m] = v;
        adj_w[m] = w;
        adj_next[m] = head[u];
        head[u] = m++;
        adj_to[m] = u;
        adj_w[m] = w;
        adj_next[m] = head[v];
        head[v] = m++;
    }
    memset(seen, 0, (size_t)n);
    memset(depth, 0, sizeof(depth));
    memset(dist, 0, sizeof(dist));
    seen[0] = 1;
    long long sp = 0;
    stack_node[sp] = 0;
    stack_parent[sp] = 0;
    sp++;
    while (sp > 0) {
        sp--;
        long long u = stack_node[sp];
        long long p = stack_parent[sp];
        up[0][u] = p;
        for (long long e = head[u]; e != -1;
             e = adj_next[e]) {
            long long v = adj_to[e];
            if (!seen[v]) {
                seen[v] = 1;
                depth[v] = depth[u] + 1;
                dist[v] = dist[u] + adj_w[e];
                stack_node[sp] = v;
                stack_parent[sp] = u;
                sp++;
            }
        }
    }
    for (long long k = 1; k < LEVELS; k++)
        for (long long v = 0; v < n; v++)
            up[k][v] = up[k - 1][up[k - 1][v]];
    for (long long i = 0; i < Q; i++) {
        long long total =
            tree_dist(queries[i][0],
                      queries[i][1])
            + tree_dist(queries[i][1],
                        queries[i][2])
            + tree_dist(queries[i][0],
                        queries[i][2]);
        ans[i] = total / 2;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long n = N;
    long long seed = 3553;
    long long check = 0;
    static long long ans[Q];
    for (long long c = 0; c < 40; c++) {
        for (long long i = 1; i < n; i++) {
            long long p =
                next_random(&seed) % i;
            long long w = 1
                + next_random(&seed) % 100000;
            edges[i - 1][0] = p;
            edges[i - 1][1] = i;
            edges[i - 1][2] = w;
        }
        for (long long i = 0; i < Q; i++) {
            queries[i][0] =
                next_random(&seed) % n;
            queries[i][1] =
                next_random(&seed) % n;
            queries[i][2] =
                next_random(&seed) % n;
        }
        minimum_weight(ans);
        for (long long i = 0; i < Q; i++)
            check = (check * 131 + ans[i] + 1)
                % 1000000007LL;
    }
    printf("40 cases: checksum %lld\n", check);
    return 0;
}

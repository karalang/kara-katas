// LeetCode #3559 bench -- C: the star
// arm (binary-lifting LCA plus
// precomputed powers of two, adjacency
// in CSR form) on 10 recursive trees
// of n = 20000 nodes with 20000
// queries each, generated in the loop
// from the LCG (seed 3559): node i
// attaches to a drawn earlier node,
// then each query draws two nodes.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got
// + 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define LEVELS 17
#define MOD 1000000007LL

static long long lca(long long *up,
                     long long *depth,
                     long long stride,
                     long long a, long long b) {
    if (depth[a] < depth[b]) {
        long long tmp = a;
        a = b;
        b = tmp;
    }
    long long diff = depth[a] - depth[b];
    long long k = 0;
    while (diff > 0) {
        if (diff % 2 == 1) a = up[k * stride + a];
        diff /= 2;
        k += 1;
    }
    if (a == b) return a;
    for (k = LEVELS - 1; k >= 0; k--) {
        if (up[k * stride + a]
                != up[k * stride + b]) {
            a = up[k * stride + a];
            b = up[k * stride + b];
        }
    }
    return up[a];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long n = 20000;
    long long q = 20000;
    long long seed = 3559;
    long long check = 0;
    long long *ea = malloc(sizeof(long long)
        * (size_t)(n - 1));
    long long *eb = malloc(sizeof(long long)
        * (size_t)(n - 1));
    long long *qa = malloc(sizeof(long long)
        * (size_t)q);
    long long *qb = malloc(sizeof(long long)
        * (size_t)q);
    long long *offset = malloc(sizeof(long long)
        * (size_t)(n + 2));
    long long *adj = malloc(sizeof(long long)
        * (size_t)(2 * (n - 1)));
    long long *cursor = malloc(sizeof(long long)
        * (size_t)(n + 2));
    long long *up = malloc(sizeof(long long)
        * (size_t)(LEVELS * (n + 1)));
    long long *depth = malloc(sizeof(long long)
        * (size_t)(n + 1));
    long long *pow2 = malloc(sizeof(long long)
        * (size_t)(n + 1));
    long long *stack = malloc(sizeof(long long)
        * (size_t)(n + 1));
    char *seen = malloc((size_t)(n + 1));
    for (long long c = 0; c < 10; c++) {
        for (long long i = 2; i <= n; i++) {
            ea[i - 2] = 1 + next_random(&seed)
                % (i - 1);
            eb[i - 2] = i;
        }
        for (long long i = 0; i < q; i++) {
            qa[i] = 1 + next_random(&seed) % n;
            qb[i] = 1 + next_random(&seed) % n;
        }
        memset(offset, 0, sizeof(long long)
            * (size_t)(n + 2));
        for (long long i = 0; i < n - 1; i++) {
            offset[ea[i] + 1] += 1;
            offset[eb[i] + 1] += 1;
        }
        for (long long i = 1; i <= n + 1; i++) {
            offset[i] += offset[i - 1];
        }
        memcpy(cursor, offset, sizeof(long long)
            * (size_t)(n + 2));
        for (long long i = 0; i < n - 1; i++) {
            adj[cursor[ea[i]]++] = eb[i];
            adj[cursor[eb[i]]++] = ea[i];
        }
        for (long long i = 0; i < LEVELS * (n + 1);
                i++) {
            up[i] = 1;
        }
        memset(depth, 0, sizeof(long long)
            * (size_t)(n + 1));
        memset(seen, 0, (size_t)(n + 1));
        seen[1] = 1;
        long long sp = 0;
        stack[sp++] = 1;
        while (sp > 0) {
            long long u = stack[--sp];
            for (long long j = offset[u];
                    j < offset[u + 1]; j++) {
                long long v = adj[j];
                if (!seen[v]) {
                    seen[v] = 1;
                    depth[v] = depth[u] + 1;
                    up[v] = u;
                    stack[sp++] = v;
                }
            }
        }
        for (long long k = 1; k < LEVELS; k++) {
            for (long long v = 1; v <= n; v++) {
                up[k * (n + 1) + v] =
                    up[(k - 1) * (n + 1)
                        + up[(k - 1) * (n + 1) + v]];
            }
        }
        pow2[0] = 1;
        for (long long i = 1; i <= n; i++) {
            pow2[i] = pow2[i - 1] * 2 % MOD;
        }
        for (long long i = 0; i < q; i++) {
            long long w = lca(up, depth, n + 1,
                              qa[i], qb[i]);
            long long dist = depth[qa[i]]
                + depth[qb[i]] - 2 * depth[w];
            long long got = dist == 0
                ? 0 : pow2[dist - 1];
            check = (check * 131 + got + 1) % MOD;
        }
    }
    printf("10 cases: checksum %lld\n", check);
    return 0;
}

/* LeetCode #2603 bench -- C: 20 random trees from the LCG, 1..32768
vertices each (vertex i hangs off a uniform earlier
vertex, then a coin with probability 1/8), the star
leaf-pruning arm on each, n and the answer folded
into the checksum.
   Adjacency is compressed into CSR arrays where the
   others keep a list of lists. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long collect_coins(const long long *coins,
                               long long n,
                               const long long *eu,
                               const long long *ev) {
    if (n <= 1) return 0;
    long long m = n - 1;
    long long *degree = calloc((size_t)n, sizeof *degree);
    for (long long e = 0; e < m; e++) {
        degree[eu[e]]++;
        degree[ev[e]]++;
    }
    long long *offset = malloc((size_t)(n + 1) * sizeof *offset);
    offset[0] = 0;
    for (long long u = 0; u < n; u++)
        offset[u + 1] = offset[u] + degree[u];
    long long *adj = malloc((size_t)(2 * m) * sizeof *adj);
    long long *cursor = malloc((size_t)n * sizeof *cursor);
    memcpy(cursor, offset, (size_t)n * sizeof *cursor);
    for (long long e = 0; e < m; e++) {
        adj[cursor[eu[e]]++] = ev[e];
        adj[cursor[ev[e]]++] = eu[e];
    }
    free(cursor);
    char *removed = calloc((size_t)n, sizeof *removed);
    long long *queue = malloc((size_t)n * sizeof *queue);
    long long qh = 0, qt = 0;
    for (long long u = 0; u < n; u++)
        if (degree[u] == 1 && coins[u] == 0) queue[qt++] = u;
    while (qh < qt) {
        long long u = queue[qh++];
        if (removed[u] || coins[u] == 1 || degree[u] != 1)
            continue;
        removed[u] = 1;
        for (long long i = offset[u]; i < offset[u + 1]; i++) {
            long long v = adj[i];
            if (!removed[v]) {
                degree[v]--;
                if (degree[v] == 1 && coins[v] == 0)
                    queue[qt++] = v;
            }
        }
    }
    long long *leaves = malloc((size_t)n * sizeof *leaves);
    for (int layer = 0; layer < 2; layer++) {
        long long nl = 0;
        for (long long u = 0; u < n; u++)
            if (!removed[u] && degree[u] == 1)
                leaves[nl++] = u;
        for (long long i = 0; i < nl; i++) removed[leaves[i]] = 1;
        for (long long i = 0; i < nl; i++) {
            long long u = leaves[i];
            for (long long j = offset[u]; j < offset[u + 1]; j++) {
                long long v = adj[j];
                if (!removed[v]) degree[v]--;
            }
        }
    }
    long long kept = 0;
    for (long long e = 0; e < m; e++)
        if (!removed[eu[e]] && !removed[ev[e]]) kept++;
    free(degree);
    free(offset);
    free(adj);
    free(removed);
    free(queue);
    free(leaves);
    return 2 * kept;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold(long long check, long long got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    long long seed = 2603;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        long long *eu = malloc((size_t)n * sizeof *eu);
        long long *ev = malloc((size_t)n * sizeof *ev);
        for (long long i = 1; i < n; i++) {
            eu[i - 1] = next_random(&seed) % i;
            ev[i - 1] = i;
        }
        long long *coins = malloc((size_t)n * sizeof *coins);
        for (long long i = 0; i < n; i++)
            coins[i] = next_random(&seed) % 8 == 0 ? 1 : 0;
        check = fold(check, n);
        check = fold(check, collect_coins(coins, n, eu, ev));
        free(eu);
        free(ev);
        free(coins);
    }
    printf("20 random trees: checksum %lld\n", check);
    return 0;
}

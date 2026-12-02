// LeetCode #3108 bench -- the ★ arm: union-find with path
// halving joins the components and keeps each root's AND of its edges;
// nodes apart answer -1.
#include <stdio.h>
#include <stdlib.h>

static long find(long *parent, long x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static void minimum_cost(long n, const long long *edges, long m, const long *query, long q, long *parent, long long *cost, long long *answers) {
    for (long i = 0; i < n; i++) {
        parent[i] = i;
        cost[i] = -1;
    }
    for (long i = 0; i < m; i++) {
        long a = find(parent, (long)edges[3 * i]);
        long b = find(parent, (long)edges[3 * i + 1]);
        long long joined = cost[a] & cost[b] & edges[3 * i + 2];
        parent[a] = b;
        cost[b] = joined;
    }
    for (long i = 0; i < q; i++) {
        long s = query[2 * i], t = query[2 * i + 1];
        if (s == t) {
            answers[i] = 0;
            continue;
        }
        long a = find(parent, s);
        long b = find(parent, t);
        answers[i] = a == b ? cost[a] : -1;
    }
}

static long long seed = 3108;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void other_pair(long n, long *pair) {
    long s = next_random() % n;
    long t = (s + 1 + next_random() % (n - 1)) % n;
    pair[0] = s;
    pair[1] = t;
}

int main(void) {
    const int count = 10;
    const long n = 100000, m = 60000, q = 200000;
    long long *edges = malloc(sizeof(long long) * 3 * m * count);
    long *query = malloc(sizeof(long) * 2 * q * count);
    for (int c = 0; c < count; c++) {
        // each weight all 30 low bits but one
        for (long i = 0; i < m; i++) {
            long pair[2];
            other_pair(n, pair);
            long long *e = edges + 3 * (c * m + i);
            e[0] = pair[0];
            e[1] = pair[1];
            e[2] = 1073741823LL - (1LL << (next_random() % 30));
        }
        for (long i = 0; i < q; i++) other_pair(n, query + 2 * (c * q + i));
    }
    long *parent = malloc(sizeof(long) * n);
    long long *cost = malloc(sizeof(long long) * n);
    long long *answers = malloc(sizeof(long long) * q);
    long long check = 0;
    for (int c = 0; c < count; c++) {
        minimum_cost(n, edges + 3 * c * m, m, query + 2 * c * q, q, parent, cost, answers);
        for (long i = 0; i < q; i++) check = (check * 31 + answers[i] + 1) % 1000000007;
    }
    printf("%d graphs of %ld nodes, %ld edges, %ld queries: checksum %lld\n", count, n, m, q, check);
    free(answers);
    free(cost);
    free(parent);
    free(query);
    free(edges);
    return 0;
}

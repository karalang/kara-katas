// LeetCode #3515 bench -- C: the star arm
// (Euler tour plus a Fenwick tree: subtree
// range-add of each update's delta, point
// query at tin[x] added to the initial root
// distance) on 30 random cases of
// n = 10000, q = 10000 from the LCG (seed
// 3515): a random recursive tree with
// weights in 1..=10000, then queries drawn
// half updates of a uniform edge, half
// distance queries. Adjacency is flat
// linked lists over static arrays; the
// Euler/Fenwick mechanism is the star
// arm's. Generation is inside the timed
// region. The checksum folds in every
// answer.
#include <stdio.h>
#include <string.h>

#define N 10000
#define Q 10000

static int eu[N], ev[N];
static long long ew[N];
static int qtype[Q], qa[Q], qb[Q];
static long long qw[Q];

static int head[N + 1];
static int adj_to[2 * N], adj_next[2 * N];
static long long adj_w[2 * N];
static int parent_[N + 1];
static long long edge_w[N + 1], dist_[N + 1];
static int tin[N + 1], tout[N + 1];
static long long bit[N + 3];
static int stack_u[2 * N + 2], stack_p[2 * N + 2];
static long long stack_d[2 * N + 2];
static int stack_exit[2 * N + 2];

static void fenwick_add(int idx, long long delta) {
    while (idx <= N + 1) {
        bit[idx] += delta;
        idx += idx & -idx;
    }
}

static long long fenwick_sum(int idx) {
    long long total = 0;
    while (idx > 0) {
        total += bit[idx];
        idx -= idx & -idx;
    }
    return total;
}

/* Run the star arm on the generated case,
 * folding every answer into *check. */
static void tree_queries(long long *check) {
    for (int i = 1; i <= N; i++)
        head[i] = -1;
    int m = 0;
    for (int i = 0; i < N - 1; i++) {
        adj_to[m] = ev[i];
        adj_w[m] = ew[i];
        adj_next[m] = head[eu[i]];
        head[eu[i]] = m++;
        adj_to[m] = eu[i];
        adj_w[m] = ew[i];
        adj_next[m] = head[ev[i]];
        head[ev[i]] = m++;
    }
    memset(parent_, 0, sizeof(parent_));
    memset(edge_w, 0, sizeof(edge_w));
    int timer = 1;
    int sp = 0;
    stack_u[sp] = 1;
    stack_p[sp] = 0;
    stack_d[sp] = 0;
    stack_exit[sp] = 0;
    sp++;
    while (sp > 0) {
        sp--;
        int u = stack_u[sp], p = stack_p[sp];
        long long d = stack_d[sp];
        if (stack_exit[sp]) {
            tout[u] = timer - 1;
        } else {
            tin[u] = timer++;
            dist_[u] = d;
            stack_u[sp] = u;
            stack_p[sp] = p;
            stack_d[sp] = d;
            stack_exit[sp] = 1;
            sp++;
            for (int e = head[u]; e != -1; e = adj_next[e]) {
                int v = adj_to[e];
                if (v != p) {
                    parent_[v] = u;
                    edge_w[v] = adj_w[e];
                    stack_u[sp] = v;
                    stack_p[sp] = u;
                    stack_d[sp] = d + adj_w[e];
                    stack_exit[sp] = 0;
                    sp++;
                }
            }
        }
    }
    memset(bit, 0, sizeof(bit));
    for (int i = 0; i < Q; i++) {
        if (qtype[i] == 1) {
            int child = parent_[qa[i]] == qb[i] ? qa[i] : qb[i];
            long long delta = qw[i] - edge_w[child];
            edge_w[child] = qw[i];
            fenwick_add(tin[child], delta);
            fenwick_add(tout[child] + 1, -delta);
        } else {
            long long got =
                dist_[qa[i]] + fenwick_sum(tin[qa[i]]);
            *check = (*check * 131 + got % 1000000007)
                % 1000000007;
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3515;
    long long check = 0;
    for (int c = 0; c < 30; c++) {
        for (int node = 2; node <= N; node++) {
            eu[node - 2] =
                1 + (int)(next_random(&seed) % (node - 1));
            ev[node - 2] = node;
            ew[node - 2] = 1 + next_random(&seed) % 10000;
        }
        for (int i = 0; i < Q; i++) {
            long long t = next_random(&seed) % 2;
            if (t == 0) {
                int e = (int)(next_random(&seed) % (N - 1));
                long long flip = next_random(&seed) % 2;
                qtype[i] = 1;
                qa[i] = flip == 0 ? eu[e] : ev[e];
                qb[i] = flip == 0 ? ev[e] : eu[e];
                qw[i] = 1 + next_random(&seed) % 10000;
            } else {
                qtype[i] = 2;
                qa[i] = 1 + (int)(next_random(&seed) % N);
            }
        }
        tree_queries(&check);
    }
    printf("30 random cases: checksum %lld\n", check);
    return 0;
}

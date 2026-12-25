/*
 * Bench for LeetCode #3585: the star arm on 5 cases of
 * n = 20000 nodes with 20000 queries each,
 * generated in the loop from the LCG (seed
 * 3585, continuing across cases): node i > 0
 * attaches to a uniform earlier node with
 * weight uniform in 1..1000000 (a random
 * recursive tree, expected depth O(log n)),
 * and query endpoints are uniform. Generation
 * is inside the timed region for every
 * implementation. The sink folds every answer
 * as check = (check * 131 + (got + 1) %
 * 1000000007) % 1000000007 and prints
 * "5 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

#define N 20000
#define Q 20000
#define LOG 17

static i64 depth_[N];
static i64 dist_[N];
static i64 up_[N][LOG];
static i64 stack_[N];

static i64 lca(i64 a, i64 b) {
    if (depth_[a] < depth_[b]) {
        i64 t = a; a = b; b = t;
    }
    i64 diff = depth_[a] - depth_[b];
    i64 k = 0;
    while (diff > 0) {
        if (diff % 2 == 1) a = up_[a][k];
        diff /= 2;
        k++;
    }
    if (a == b) return a;
    for (i64 j = LOG - 1; j >= 0; j--) {
        if (up_[a][j] != -1 && up_[a][j] != up_[b][j]) {
            a = up_[a][j];
            b = up_[b][j];
        }
    }
    return up_[a][0];
}

/* Adjacency in fixed rows would overflow on a
 * high-degree node, so edges are stored in
 * flat arrays sized 2*(n-1) with head links. */
static i64 head_[N];
static i64 eto[2 * N];
static i64 ew[2 * N];
static i64 enext[2 * N];

static void weighted_median(i64 n, i64 edges[][3],
                            i64 queries[][2], i64 q,
                            i64 *ans) {
    for (i64 i = 0; i < n; i++) {
        head_[i] = -1;
        depth_[i] = -1;
        dist_[i] = 0;
        for (i64 k = 0; k < LOG; k++) up_[i][k] = -1;
    }
    i64 ec = 0;
    for (i64 i = 0; i < n - 1; i++) {
        i64 a = edges[i][0], b = edges[i][1], w = edges[i][2];
        eto[ec] = b; ew[ec] = w; enext[ec] = head_[a]; head_[a] = ec++;
        eto[ec] = a; ew[ec] = w; enext[ec] = head_[b]; head_[b] = ec++;
    }
    depth_[0] = 0;
    i64 sp = 0;
    stack_[sp++] = 0;
    while (sp > 0) {
        i64 cur = stack_[--sp];
        for (i64 e = head_[cur]; e != -1; e = enext[e]) {
            i64 nb = eto[e];
            if (depth_[nb] == -1) {
                depth_[nb] = depth_[cur] + 1;
                dist_[nb] = dist_[cur] + ew[e];
                up_[nb][0] = cur;
                stack_[sp++] = nb;
            }
        }
    }
    for (i64 k = 1; k < LOG; k++) {
        for (i64 v = 0; v < n; v++) {
            i64 mid = up_[v][k - 1];
            if (mid != -1) up_[v][k] = up_[mid][k - 1];
        }
    }
    for (i64 i = 0; i < q; i++) {
        i64 u = queries[i][0], v = queries[i][1];
        if (u == v) { ans[i] = u; continue; }
        i64 w = lca(u, v);
        i64 total = dist_[u] + dist_[v] - 2 * dist_[w];
        i64 need = (total + 1) / 2;
        i64 up_len = dist_[u] - dist_[w];
        if (need <= up_len) {
            i64 cur = u;
            for (i64 j = LOG - 1; j >= 0; j--) {
                i64 anc = up_[cur][j];
                if (anc != -1 && dist_[u] - dist_[anc] < need)
                    cur = anc;
            }
            ans[i] = up_[cur][0];
        } else {
            i64 target = dist_[w] + (need - up_len);
            i64 cur = v;
            for (i64 j = LOG - 1; j >= 0; j--) {
                i64 anc = up_[cur][j];
                if (anc != -1 && depth_[anc] >= depth_[w]
                        && dist_[anc] >= target)
                    cur = anc;
            }
            ans[i] = cur;
        }
    }
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static i64 edges_[N][3];
static i64 queries_[Q][2];
static i64 ans_[Q];

int main(void) {
    i64 seed = 3585;
    i64 check = 0;
    for (int c = 0; c < 5; c++) {
        for (i64 i = 1; i < N; i++) {
            i64 p = next_random(&seed) % i;
            i64 w = 1 + next_random(&seed) % 1000000;
            edges_[i - 1][0] = p;
            edges_[i - 1][1] = i;
            edges_[i - 1][2] = w;
        }
        for (i64 i = 0; i < Q; i++) {
            queries_[i][0] = next_random(&seed) % N;
            queries_[i][1] = next_random(&seed) % N;
        }
        weighted_median(N, edges_, queries_, Q, ans_);
        for (i64 i = 0; i < Q; i++) {
            check = (check * 131 + (ans_[i] + 1) % 1000000007)
                % 1000000007;
        }
    }
    printf("5 cases: checksum %lld\n", check);
    return 0;
}
